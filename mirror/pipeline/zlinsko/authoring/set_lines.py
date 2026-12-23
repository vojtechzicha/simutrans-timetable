"""The line designs of the Zlínsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Redesigned by hand on 22 Dec 2026 (timetable of Tue 15 Dec 2026) by the rules of 18, 19 and 22 Dec 2026: a card is quick to type (plain lines there
and back on an interval, or every 480 with the real departures), never thinner than the real roads, trips to their real ends, the regular run-ons of
registers/ZLK/through.tsv as one line. What each line types and leaves off: method-check-2026-12-22.md; every run-on: through-links.tsv.
Stop names are found by substring among the line's own stops, so a renamed stop stops the run. Edit and rerun scripts/run.py."""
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
def cut(sp, fr, to, L=None):
    """the stops and minutes of one real trip between two stops: (stops, running time)"""
    t = trip(sp, L); assert S(fr) in t['S'] and S(to) in t['S'], (CUR, sp, t['dep'], t['S'][0], t['S'][-1], fr, to); i = t['S'].index(S(fr)); j = len(t['S']) - 1 - t['S'][::-1].index(S(to)); return t['S'][i:j + 1], t['times'][j] - t['times'][i]
def glue(*parts, wait=0):
    """a road put together from pieces of real trips of the same line: dict(stops, rt)"""
    st, rt = list(parts[0][0]), parts[0][1]
    for s, r in parts[1:]:
        assert st[-1] == s[0], (CUR, st[-1], s[0]); st += s[1:]; rt += r
    return dict(stops=st, rt=rt + wait)
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        st, rt = cut(sp, d['fr'], d['to']); k.setdefault('stops', st); k.setdefault('rt', rt)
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
    """a row run as another line: the bus changes number (its trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return f(*a, lines=[L], **k)
    finally: CUR = me
def X(*a, **k):
    """a row typed as exactly the real trips at its minutes (every 480), a turn of at least 2 minutes before it"""
    return leg(*a, exact=True, **{'lay': 2, **k})
def I(fr, to, at, sp=None, **k):
    """a row on a plain interval, a turn of at least 2 minutes before it"""
    return leg(fr, to, at, sp=sp, **{'lay': 2, **k})
def on(L, fr, to, sp=None, note='', **k):
    """the bus runs on at once as line L, passengers stay on (no timetable at the stop where the number changes)"""
    return as_line(L, leg, fr, to, sp=sp, note=note, **k)
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def empty(fr, to, rt, note='empty, no passengers'):
    return dict(fr=C(fr), to=C(to), untimed=True, rt=rt, stops=[C(fr), C(to)], note=note)
W8 = ['12:00', '20:00']
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if every == 480 or window: d['window'] = window or W8
    return d
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

ZL, KM, UH = 'Zlín, autobusové nádraží', 'Kroměříž, autobusové nádraží', 'Uherské Hradiště, autobusové nádraží'
UB, LU, HO = 'Uherský Brod, dopravní terminál', 'Luhačovice, autobusová stanice', 'Holešov, železniční stanice'
VK, SR, SL = 'Valašské Klobouky, autobusová stanice', 'Slavičín, Radnice', 'Slavičín, Lukšín'
BA, VI, VS, BR = 'Otrokovice, Baťov, autobusové nádraží', 'Vizovice, náměstí', 'Vsetín, dopravní terminál', 'Brno, ÚAN Zvonařka'
SK, NS, NA, NH = 'Otrokovice, Štěrkoviště', 'Napajedla, spořitelna', 'Napajedla, autobusová stanice', 'Napajedla, hospodářská škola'

# ================================================================================================ Otrokovice, Napajedla
CUR = '160'
line(CUR, [ZL, BA, 'Kvasice, náměstí', KM],
 'Zlín – Otrokovice – Tlumačov – Kvasice – Kroměříž, about hourly. The 12:50 and the 17:25 from Zlín go by Bělov instead of Tlumačov, and the 13:15 ends at Otrokovice, Baťov. '
 'Simplified: one plain line every 60, and every bus runs the whole way by Tlumačov.',
 sim('160', 60, 'Every 60, 3 buses: Zlín :25 to Kroměříž, 59 minutes; Kroměříž :40 back, 60 minutes. The real buses leave Zlín at 14:25, 15:25, 17:25 and 18:25 and Kroměříž at 15:40 and 16:40.',
     I(ZL, KM, '15:25', sp=20, core_to=BA), I(KM, ZL, '15:40', sp=57)), anchor='16:00')

CUR = '165'
line(CUR, [KM, 'Kvasice, náměstí', BA, NA, UH],
 'Kroměříž – Kvasice – Bělov – Otrokovice – Napajedla – Uherské Hradiště. In the afternoon three of six buses from Kroměříž run the whole way, the others end at Otrokovice or Napajedla; two buses also stop at the factories Otrokovice, teplárna and pneumatikárna. '
 'The 17:30 from Kroměříž really runs on from Otrokovice, Baťov as 185 to Uherské Hradiště; here everyone changes. '
 'Simplified: every bus of the main line runs the whole way by Bělov, and the short buses between Otrokovice and Napajedla, hospodářská škola (18:45 and 19:50, back 13:00, 14:03 and 19:03) have no slot; 473 stops there.',
 sim('165', 80, 'Every 80, 2 buses: Kroměříž 12:05, 13:25, 14:45, 16:05, 17:25, 18:45 to Uherské Hradiště, 78 minutes; Uherské Hradiště 12:05, 13:25, 14:45, 16:05, 17:25, 18:45 back, 70 minutes. '
     'The real buses leave Kroměříž at 12:00, 13:00, 13:35, 15:15, 17:30 and 19:30 and Uherské Hradiště at 12:00, 13:40, 14:45 and 15:50.',
     I(KM, UH, '12:05', sp=3, core_to='Otrokovice, Štěrkoviště'), I(UH, KM, '13:25', sp=84)),
 sim('165 pneumatikárna', 480, 'The shift bus of the factories: Kroměříž 13:35 by Otrokovice, teplárna to pneumatikárna (40 minutes), pneumatikárna 14:18 back by teplárna to Kroměříž (42 minutes). 1 bus. The real buses run on to Uherské Hradiště and come from there.',
     X(KM, 'Otrokovice, pneumatikárna', '13:35', sp=83), X('Otrokovice, pneumatikárna', KM, '14:18', sp=4)), anchor='15:00')

CUR = '170'
line(CUR, [UH, NA, ZL],
 'Uherské Hradiště – Babice – Napajedla – Zlín, hourly: Uherské Hradiště :15, Zlín about :20. The 14:05 from Uherské Hradiště is a fast bus with fewer stops, and the 14:20 from Zlín goes round Staré Město by Tovární and the sokolovna. '
 'Off the pattern: Uherské Hradiště 12:45 and Zlín 14:45.',
 sim('170', 60, 'Every 60, 2 buses: Uherské Hradiště :15 to Zlín, 52 minutes; Zlín :20 back, 53 minutes. Seven of the nine real buses from Uherské Hradiště leave at :15 to :20, and five of the eight from Zlín at :10 or :20.',
     I(UH, ZL, '15:15', sp=25), I(ZL, UH, '16:20', sp=16)))

CUR = '471'; HA = 'Halenkovice, Na Kopci'
line(CUR, [ZL, NS, 'Spytihněv, rozcestí', HA, BA],
 'Zlín – Otrokovice – Napajedla – Spytihněv – Halenkovice: Zlín 14:25, 15:40, 16:40, 18:40, Halenkovice 12:30, 13:15, 15:40, 17:30, 19:30 (the 13:15 and 19:30 end at Otrokovice). '
 'Simplified: one plain line every 90, and every bus runs to Zlín.',
 sim('471', 90, 'Every 90, 2 buses: Zlín 12:35, 14:05, 15:35, 17:05, 18:35 to Halenkovice, 49 minutes; Halenkovice 12:40, 14:10, 15:40, 17:10, 18:40 back, 50 minutes.',
     I(ZL, HA, '15:35', sp=21), I(HA, ZL, '15:40', sp=22, core_to=NS)))

CUR = '472'; ZT = 'Žlutava, točna'
line(CUR, [SK, BA, NS, ZT, ZL],
 'Otrokovice – Napajedla – Žlutava, and two afternoon buses from Zlín. '
 'Simplified: Otrokovice – Žlutava is one plain line every 120; the buses from Zlín keep their real minutes.',
 sim('472', 120, 'Every 120, 1 bus: Otrokovice, Štěrkoviště 12:03, 14:03, 16:03, 18:03 (Baťov 12:05 …) to Žlutava, 29 minutes; Žlutava 12:44, 14:44, 16:44, 18:44 back, 26 minutes. '
     'The real buses leave Baťov at 12:05, 14:27 and 15:39, Napajedla at 19:10 and Žlutava at 12:44 and 15:04.',
     I(SK, ZT, None, sp=19, knot=BA, knot_at=['12:05'], knot_rt=2, notvia=[ZL]), I(ZT, SK, '12:44', sp=22, core_to=NS, notvia=[ZL])),
 sim('472 Zlín', 480, 'Zlín 13:40, 16:20 to Žlutava (36 to 44 minutes); Žlutava 14:26, 17:05 back to Zlín (32 minutes). 1 bus. The real 14:26 ends at Napajedla.',
     X(ZL, ZT, ['13:40', '16:20'], sp=21), X(ZT, ZL, ['14:26', '17:05'], sp=26, core_to=NS)))

CUR = '473'; KO = 'Komárov'
line(CUR, [ZL, NS, NH, KO],
 'Zlín – Malenovice – Napajedla, hospodářská škola, with some buses on to Komárov (Zlín 18:10, back 12:10 and 13:05) and one to Oldřichovice (Zlín 14:15). '
 'Simplified: one plain line every 80, and every bus runs to Komárov; the 14:08 from the factory Napajedla, závod Slávia starts here at hospodářská škola, the next stop, 2 minutes further on. Oldřichovice and Pohořelice are on 474. The bus has no spare minute: if it runs late, the line needs a second one.',
 sim('473', 80, 'Every 80, 1 bus: Zlín 12:25, 13:45, 15:05, 16:25, 17:45, 19:05 by Napajedla, hospodářská škola to Komárov, 36 minutes; Komárov 13:03, 14:23, 15:43, 17:03, 18:23, 19:43 back, 39 minutes (hospodářská škola 8 minutes later). '
     'The real buses leave Zlín at 12:25, 13:25, 13:55, 14:15, 15:00 and 18:10 and hospodářská škola at 12:18, 14:10, 14:35 and 15:35.',
     I(ZL, KO, '15:05', core_to=NS, **glue(cut(11, ZL, NH), cut(19, NH, KO))), I(KO, ZL, None, knot=NH, knot_at=['15:51'], knot_rt=8, **glue(cut(12, KO, NH), cut(20, NH, ZL)))), anchor='15:00')

CUR = '474'
line(CUR, [BA, NA, 'Oldřichovice', KO],
 'Otrokovice – Napajedla – Pohořelice – Oldřichovice – Komárov, on several roads and many buses only part of the way: from Otrokovice 13:20 and 14:30, from Napajedla 12:37, 16:05 and 17:13; from Komárov 14:15, 15:15, 17:39 and 18:45, from Oldřichovice 15:03 and 16:20. '
 'Simplified: one plain line every 90, and every bus runs the whole way by Pohořelice and Oldřichovice. The straight road by Prusinky and Napajedla, hospodářská škola are on 473. The bus has no spare minute: if it runs late, the line needs a second one.',
 sim('474', 90, 'Every 90, 1 bus: Otrokovice, Baťov 12:20, 13:50, 15:20, 16:50, 18:20, 19:50 (Napajedla 19 minutes later) to Komárov, 45 minutes; Komárov 13:08, 14:38, 16:08, 17:38, 19:08 back, 40 minutes.',
     I(BA, KO, None, knot=NA, knot_at=['12:39'], knot_rt=19, core_to='Oldřichovice', **glue((trip(17)['S'][:trip(17)['S'].index(S(NA)) + 1], 19), cut(13, NA, KO))),
     I(KO, BA, None, knot=NS, knot_at=['13:28'], knot_rt=20, **glue(cut(28, KO, NS), (trip(22)['S'][trip(22)['S'].index(S(NS)):], 20)))))

CUR = '480'; BZ = 'Březnice, točna'
line(CUR, [ZL, BZ], 'Zlín – Březnice, one bus there and back: Zlín 12:30, 13:30, 14:15, 15:00, 15:40, 17:10, 18:25. Simplified: one plain line every 60.',
 sim('480', 60, 'Every 60, 1 bus: Zlín :15 to Březnice, točna; Březnice :35 back. 15 minutes each way.', I(ZL, BZ, '14:15', sp=15), I(BZ, ZL, '14:35', sp=76)))

CUR = '460'
line(CUR, [ZL, 'Zlín, Malenovice, škola', 'Karlovice, točna'],
 'A round from Zlín through Malenovice, Karlovice, Lhota and Salaš back to Zlín, about every 70 minutes: Zlín 12:25, 13:17, 14:35, 15:50, 16:55, 18:25. The 16:55 goes round Salaš the other way.',
 sim('460', 80, 'Every 80, 1 bus: Zlín 13:15, 14:35, 15:55, 17:15, 18:35, 19:55, 60 minutes round.', I(ZL, ZL, '14:35', sp=21)))

CUR = '456'; LC = 'Lechotice'
line(CUR, [BA, 'Mysločovice', LC],
 'Otrokovice – Terezov – Machová – Mysločovice – Lechotice, a few trips a day; in the afternoon one bus there and back.',
 sim('456', 480, 'Lechotice 13:15 to Otrokovice, Baťov (20 minutes), everyone off, empty to Štěrkoviště; Štěrkoviště 14:25 back to Lechotice (24 minutes). 1 bus.',
     X(LC, BA, '13:15', sp=8), empty(BA, SK, 2), X(SK, LC, '14:25', sp=7)))

# ================================================================================================ Holešov
CUR = '152'
line(CUR, [ZL, 'Fryšták, náměstí', HO],
 'Zlín – Fryšták – Lukoveček – Přílepy – Holešov, every 30 minutes in the afternoon: Zlín :15 and :45 (no 13:45; hourly from 17:45), Holešov :05 and :35 (hourly from 16:35).',
 sim('152', 30, 'Every 30, 3 buses: Zlín :15 and :45, Holešov :05 and :35. 33 minutes out, 35 back.', leg(ZL, HO, 15), leg(HO, ZL, 5), window=['15:00', '17:00']))

CUR = '153'
line(CUR, [ZL, 'Racková, Obecní úřad', 'Žeranovice', HO],
 'Zlín – Mladcová – Racková – Žeranovice – Holešov, hourly: Zlín :35, Holešov :45. In the peak one more bus runs: Zlín 14:05 to Žeranovice, back 14:29, Zlín 15:05 to Holešov, back 16:15 (there is no 16:45). '
 'Some buses from Zlín go round Čepkov and Mladcová, hřiště (13:35, 15:35, 16:35); the hourly line does. The Holešov 15:15 is off the pattern.',
 sim('153', 60, 'Every 60, 2 buses: Zlín :35 to Holešov, Holešov :45 back, 35 minutes each way.', leg(ZL, HO, 35, stops_via=['Zlín, Čepkov']), leg(HO, ZL, 45), window=['13:30', '15:30']),
 sim('153 peak', 480, 'The second bus of the peak: Zlín 14:05 to Žeranovice (23 minutes), 14:29 back (21); Zlín 15:05 to Holešov (35), Holešov 16:15 back (35). 1 bus; at Žeranovice it turns in 1 minute, as in the timetable.',
     X(ZL, 'Žeranovice', '14:05', sp=23), X('Žeranovice', ZL, '14:29', sp=26, lay=1), X(ZL, HO, '15:05', sp=27), X(HO, ZL, '16:15', sp=34)))

CUR = '154'; LE, MY = 'Lechotice', 'Mysločovice'
line(CUR, [ZL, MY, LE, HO],
 'Zlín – Malenovice – Tečovice – Sazovice – Mysločovice – Lechotice, by several roads (round Hostišová or not, by Míškovice or straight), some buses only to Mysločovice or Míškovice. Other buses of 154 run Holešov – Ludslavice – Kurovice – Míškovice – Lechotice. '
 'Simplified: the main line is one plain line every 60, and every bus runs by Hostišová and Míškovice to Lechotice.',
 sim('154', 60, 'Every 60, 2 buses: Zlín :45 to Lechotice, 44 minutes; Lechotice :33 back, 52 minutes. The real buses leave Zlín between 12:10 and 18:40 at uneven minutes (15:45 and 16:45 among them) and Lechotice at 12:30, 13:30, 14:50, 16:33, 17:30 and 19:25.',
     I(ZL, LE, '15:45', sp=39, core_to=MY), I(LE, ZL, '16:33', core_to='Tečovice, střed', **glue(cut(20, LE, MY), cut(30, MY, ZL)))),
 sim('154 Mysločovice', 480, 'The peak bus: Mysločovice 12:41, 13:45 to Zlín (25 minutes); Zlín 13:15, 16:00 to Mysločovice (26 minutes). 1 bus.',
     X(MY, ZL, ['12:41', '13:45'], sp=28), X(ZL, MY, ['13:15', '16:00'], sp=23)),
 sim('154 Holešov', 480, 'Holešov 12:55 to Lechotice; Lechotice 15:00 to Holešov; Holešov 15:45 to Lechotice, everyone off, empty back. 31 to 34 minutes each way, 1 bus.',
     X(HO, LE, '12:55', sp=26), X(LE, HO, '15:00', sp=31), X(HO, LE, '15:45', sp=38), empty(LE, HO, 20)), anchor='16:00')

# ================================================================================================ Zlín – Slušovice, Vsetín, Vizovice
CUR = '130'; VM, SD = 'Všemina, točna', 'Slušovice, Dlouhá'
line(CUR, [ZL, SD, VM, 'Liptál, Na Špici', VS],
 'Zlín – Slušovice – Všemina – Liptál – Vsetín, with short buses Zlín – Všemina, Zlín – Liptál and Vsetín – Liptál, by two roads between Zlín and Slušovice (Klečůvka and Veselá, or Lípa and the dam). '
 'Simplified: Zlín – Vsetín is one plain line every 60 by Klečůvka, and Zlín – Všemina one every 120 by Lípa; the short buses count on them.',
 sim('130', 60, 'Every 60, 3 buses: Zlín :20 to Vsetín, 68 minutes; Vsetín :00 back, 69 minutes. The real through buses leave Zlín at 12:00, 13:20, 14:20, 15:30, 17:25, 18:05 and 19:55 and Vsetín at 12:15, 13:00, 13:55, 14:45, 16:10 and 19:00.',
     I(ZL, VS, '14:20', sp=57), I(VS, ZL, '13:00', sp=62)),
 sim('130 Všemina', 120, 'Every 120, 1 bus: Zlín 12:50, 14:50, 16:50, 18:50 to Všemina, točna, 45 minutes; Všemina 13:50, 15:50, 17:50, 19:50 back, 42 minutes. The real buses leave Zlín at 12:50, 14:35, 15:00 (both on to Liptál), 16:45 and 18:50 and Všemina at 13:50, 15:33, 17:35 and 19:55.',
     I(ZL, VM, '12:50', sp=15, notvia=[VS]), I(VM, ZL, '13:50', sp=24, notvia=[VS])), anchor='15:00')

CUR = '430'; PL = 'Podkopná Lhota, Moravan'
line(CUR, [ZL, SD, 'Trnava, škola', PL],
 'Zlín – Slušovice – Trnava – Podkopná Lhota, six buses out in the afternoon (Zlín 14:10, 14:30, 14:55, 16:10, 16:50, 18:50) and six back (12:40, 14:55, 15:15, 16:00, 17:45, 19:45; the 15:15 and 19:45 end at Slušovice). '
 'The 14:55 from Zlín goes by Klečůvka, the 16:50 and 18:50 and the 17:45 and 19:45 back go round Hrobice. Simplified: one plain line every 60 by Lípa, and every bus goes round Hrobice, while in reality some go straight.',
 sim('430', 60, 'Every 60, 2 buses: Zlín :00 by Březová and Hrobice to Podkopná Lhota, 50 minutes; Podkopná Lhota :00 back by Hrobice, 45 minutes.',
     I(ZL, PL, '15:00', sp=27), I(PL, ZL, '15:00', sp=28, core_to=SD)), anchor='15:00')

CUR = '425'; HR, OS = 'Hrobice, restaurace', 'Ostrata, horní zastávka'
line(CUR, [ZL, 'Hvozdná, dolní zastávka', OS, HR],
 'Zlín – Lužkovice – Hvozdná – Ostrata – Hrobice: Zlín 12:20, 13:45, 14:30, 15:50 (on to Slušovice), 16:40 and 18:30 (to Ostrata), back from Slušovice 12:30, Ostrata 13:50, 14:45, 17:10, 19:00 and Hrobice 15:10. '
 'Simplified: one plain line every 80, and every bus runs to Hrobice; Hrobice – Slušovice is on 432.',
 sim('425', 80, 'Every 80, 1 bus: Zlín 13:10, 14:30, 15:50, 17:10, 18:30, 19:50 to Hrobice, 33 minutes; Hrobice 12:30, 13:50, 15:10, 16:30, 17:50, 19:10 back (Ostrata 5 minutes later), 35 minutes.',
     I(ZL, HR, '14:30', sp=15, core_to=OS), I(HR, ZL, None, sp=24, knot=OS, knot_at=['15:15'], knot_rt=5)))

CUR = '432'
line(CUR, [ZL, SD, HR, OS],
 'Zlín – Slušovice – Březová – Hrobice – Ostrata: Zlín 12:45, 13:30, 14:30 (to Hrobice) and 16:15, back from Hrobice 12:55, 14:15 and 15:06 and from Ostrata 13:35. The 13:30 goes by Lípa and the computing centre, the others by Klečůvka. '
 'Simplified: one plain line every 120, and every bus runs to Ostrata.',
 sim('432', 120, 'Every 120, 1 bus: Zlín 12:35, 14:35, 16:35, 18:35 by Klečůvka and Březová to Ostrata, 49 minutes; Ostrata 13:35, 15:35, 17:35, 19:35 back by Březová and Lípa (Hrobice 4 minutes later), 38 minutes.',
     I(ZL, OS, '14:35', sp=9, core_to=HR), I(OS, ZL, None, knot=HR, knot_at=['13:39'], knot_rt=4, **glue(cut(12, OS, HR), cut(16, HR, ZL)))))

CUR = '421'; UBL = 'Ublo, MŠ'
line(CUR, [ZL, VI, 'Vizovice, Chrastěšov, střed', UBL],
 'Vizovice – Chrastěšov – Lutonina – Ublo, five buses each way in the afternoon (Vizovice 12:10, 13:45, 14:10, 15:10, 16:10; Ublo 12:30, 14:05, 14:30, 15:30, 16:30), some of them from or to Zlín (Zlín 13:20 and 15:45, Ublo 14:30). The 12:03 from Zlín ends at Vizovice. '
 'Simplified: one plain line every 90, and every bus runs to and from Zlín.',
 sim('421', 90, 'Every 90, 1 bus: Zlín 13:20, 14:50, 16:20, 17:50, 19:20 (Vizovice 25 minutes later) to Ublo, 41 minutes; Ublo 12:35, 14:05, 15:35, 17:05, 18:35 back, 42 minutes.',
     I(ZL, UBL, None, sp=21, knot=VI, knot_at=['13:45'], knot_rt=25), I(UBL, ZL, '14:05', sp=24, core_to=VI)))

CUR = '431'; RA, ZJ, LT = 'Zádveřice-Raková, Raková', 'Zádveřice-Raková, Zádveřice, Jednota', 'Vizovice, Lázeňská točna'
line(CUR, [VI, ZJ, RA, SD, LT],
 'Vizovice – Zádveřice – Raková, once a day on to Slušovice, and a short shuttle in Vizovice to Lázeňská točna. Vizovice 13:10, 14:45, 16:10 and 16:47 to Raková; three of them turn in Raková and end at Zádveřice, Jednota. '
 'Simplified: one bus does both, to Lázeňská točna and back and then the round by Raková back to Vizovice.',
 sim('431', 90, 'Every 90, 1 bus: Vizovice, náměstí 12:55, 14:25, 15:55, 17:25, 18:55 to Lázeňská točna, back 13:01, 14:31, 16:01, 17:31, 19:01, 4 minutes each way; then Vizovice 13:10, 14:40, 16:10, 17:40, 19:10 by Zádveřice to Raková and back to Vizovice, 24 minutes round. '
     'The real buses to Lázeňská točna leave at 12:00, 13:55, 14:45 and 15:55, back at 12:06, 14:05, 14:55 and 15:59.',
     I(VI, LT, '15:55', sp=25), I(LT, VI, '16:01', sp=26),
     I(VI, VI, '13:10', core_to=RA, notvia=[SD], stops=trip(24)['S'] + [S('Vizovice, Razov'), S(VI)], rt=24)),
 sim('431 Slušovice', 480, 'Vizovice 13:55 by Raková to Slušovice (22 minutes), Slušovice 14:20 back by Zádveřice (14 minutes). 1 bus.', X(VI, SD, '13:55', sp=22), X(SD, VI, '14:20', sp=19)), anchor='15:00')

CUR = '500'
line(CUR, [ZL, VI, 'Horní Lideč, rozcestí', VK],
 'Zlín – Vizovice – Bratřejov – Pozděchov – Lidečko – Horní Lideč – Valašské Klobouky: Zlín 12:45, 14:15, 15:05, 17:10, 18:00, 19:25, Valašské Klobouky 12:00, 13:30, 14:20, 17:15. The 18:00 from Zlín goes round Študlov. '
 'Simplified: one plain line every 80.',
 sim('500', 80, 'Every 80, 2 buses: Zlín 12:45, 14:05, 15:25, 16:45, 18:05, 19:25 to Valašské Klobouky, 69 minutes; Valašské Klobouky 12:50, 14:10, 15:30, 16:50, 18:10, 19:30 back, 70 minutes.',
     I(ZL, VK, '12:45', sp=16), I(VK, ZL, '14:10', sp=17)))

# ================================================================================================ Zlín – Lukov, Držková, Štípa
CUR = '440'; DR, LK = 'Držková, točna', 'Lukov, točna'
line(CUR, [ZL, 'Lukov, Domov důchodců', 'Vlčková, rozcestí', DR],
 'Zlín – Štípa – Lukov – Vlčková – Kašava – Držková: Zlín 14:10, 16:25 (to Lukov), 18:50, Držková 12:46 and 15:15, Lukov 16:09 and 19:09. The buses of 443 run to Držková by Fryšták. '
 'Simplified: one plain line every 120, every bus round Vlčková to Držková.',
 sim('440', 120, 'Every 120, 1 bus: Zlín 12:10, 14:10, 16:10, 18:10 to Držková, 38 minutes; Držková 13:15, 15:15, 17:15, 19:15 back, 41 minutes.',
     I(ZL, DR, '14:10', sp=17, core_to='Lukov, Domov důchodců'), I(DR, ZL, '15:15', sp=18)))

CUR = '443'
line(CUR, [ZL, 'Fryšták, náměstí', 'Lukov, Domov důchodců', 'Vlčková, točna', DR],
 'Zlín – Fryšták – Lukov – Vlčková – Držková: Zlín 16:00 (round Vítová, to Vlčková) and 16:40, Držková 17:27 and 19:30. '
 'This is the regular timetable. Until 28 February 2027 the buses go round by Fryšták, Dolní Ves instead of Fryšták, náměstí.',
 sim('443', 240, 'Every 240, 1 bus: Zlín 12:40, 16:40 to Držková, 42 minutes; Držková 13:27, 17:27 back, 34 minutes. The 16:40 and the 17:27 are real, the 12:40 and 13:27 are not.',
     I(ZL, DR, '16:40', sp=9, core_to='Vlčková, točna'), I(DR, ZL, '17:27', sp=8)))

CUR = '442'; FN, DV = 'Fryšták, náměstí', 'Fryšták, Dolní Ves, točna'
line(CUR, [ZL, FN, DV, 'Fryšták, Vítová, točna', LK],
 'Zlín – Fryšták – Vítová – Lukov. In the afternoon one bus shuttles Lukov – Fryšták, every 30 minutes until 14:43, and a few buses run to and from Zlín (Zlín 14:35 round Dolní Ves, 15:15 and 18:15, Lukov 14:43 and 16:43). '
 'This is the regular timetable. Until 28 February 2027 every bus goes to Dolní Ves instead of Fryšták, náměstí. '
 'Simplified: the shuttle is one plain line every 60 round Vítová, and the buses from Zlín are one every 120, all round Dolní Ves like the 14:35, the only bus there.',
 sim('442', 60, 'Every 60, 1 bus: Fryšták, náměstí :00 round Vítová to Lukov, Lukov :13 back round Vítová, 12 minutes each way; at Lukov it turns in 1 minute, as in the timetable. In the timetable about half of the shuttles go round Vítová.',
     I(FN, LK, '14:00', sp=25, notvia=[ZL]), I(LK, FN, '14:13', sp=26, notvia=[ZL], lay=1)),
 sim('442 Zlín', 120, 'Every 120, 1 bus: Zlín 13:15, 15:15, 17:15, 19:15 by Fryšták, náměstí, round Dolní Ves and round Vítová to Lukov, 37 minutes; Lukov 12:43, 14:43, 16:43, 18:43 straight to Zlín, 22 minutes. The Zlín 15:15 and the Lukov 14:43 and 16:43 are real.',
     I(ZL, LK, '15:15', sp=27), I(LK, ZL, '14:43', sp=28)), anchor='15:00')

CUR = '445'; ST = 'Zlín, Štípa, škola'
line(CUR, [ZL, ST, OS],
 'Zlín – Štípa – Hvozdná – Ostrata: Zlín 12:30 and 15:20 to Ostrata, and between them a short shuttle Ostrata – Štípa, škola. Buses to Zlín run only in the morning.',
 sim('445', 480, 'Zlín 12:30, 15:20 to Ostrata (23 to 30 minutes), everyone off, empty back. 1 bus.', X(ZL, OS, ['12:30', '15:20'], sp=7), empty(OS, ZL, 20)),
 sim('445 Štípa', 480, 'Ostrata 13:25, 14:05 to Štípa, škola (10 minutes), back 13:40, 14:18 (9 minutes). 1 bus.', X(OS, ST, ['13:25', '14:05'], sp=4), X(ST, OS, ['13:40', '14:18'], sp=3)))

# ================================================================================================ Zlín – Uherský Brod, Luhačovice
CUR = '192'; VO, DB = 'Velký Ořechov, autobusová stanice', 'Dobrkovice, náves'
line(CUR, [ZL, VO, DB, UB],
 'Zlín – Bohuslavice – Velký Ořechov – Dobrkovice – Uherský Brod, about hourly at no fixed minute; two buses go round Kelníky. '
 'The 14:00 from Uherský Brod, Prakšická really runs on as 353 to Vlčnov and the 16:20 from Uherský Brod from Velký Ořechov as 385 to Bílovice; here everyone changes. '
 'Simplified: one plain line every 60; the 12:45 round Kelníky keeps its real minutes, the 14:25 round Kelníky to Uherský Brod is the 14:20 here. Kelníky also has buses of Uherskohradišťsko.',
 sim('192', 60, 'Every 60, 2 buses: Zlín :20 to Uherský Brod, Uherský Brod :20 back, 50 minutes each way. The real buses leave Zlín at 12:15, 13:25, 14:05, 15:20, 16:20, 17:20 and 18:30 and Uherský Brod at 12:20, 14:10, 14:55, 15:40, 17:20, 18:45 and 19:50.',
     I(ZL, UB, '15:20', sp=30, core_to=VO), I(UB, ZL, '17:20', sp=71, core_to=VO)),
 sim('192 Kelníky', 480, 'Zlín 12:45 round Kelníky to Dobrkovice (44 minutes), Dobrkovice 13:30 back to Zlín (40). 1 bus; at Dobrkovice it turns in 1 minute, as in the timetable.',
     X(ZL, DB, '12:45', sp=38), X(DB, ZL, '13:30', sp=23, lay=1)), anchor='15:00')

CUR = '190'
line(CUR, [ZL, 'Biskupice, Obecní úřad', LU, UB],
 'Zlín – Biskupice – (Luhačovice) – Uherský Brod, and Uherský Brod – Luhačovice, from where buses run on as 520 by Dolní Lhota to Zlín (Uherský Brod 15:40 to Zlín and 16:20 to Dolní Lhota, passengers stay on). So the line here is a round: out as 190, back as 190 and 520. '
 'More buses Uherský Brod – Luhačovice are on 521 + 190. '
 'The 15:00 from Zlín really runs on from Luhačovice as 391 to Bojkovice and the 11:55 from Uherský Brod as 532 to Ludkovice; here everyone changes. '
 'Simplified: one plain round every 80, and every bus from Zlín calls at Luhačovice.',
 sim('190 + 520', 80, 'Every 80, 2 buses: Zlín 12:52, 14:12, 15:32, 16:52, 18:12, 19:32 as 190 through Luhačovice to Uherský Brod, 60 minutes; Uherský Brod 12:35, 13:55, 15:15, 16:35, 17:55, 19:15 as 190 to Luhačovice (20 minutes), on at once as 520 by Dolní Lhota to Zlín (45 minutes). '
     'The real buses leave Zlín at 12:45, 13:45, 14:30, 15:00, 15:20, 17:00 and 17:35 and Luhačovice as 520 at 14:15, 15:05, 16:05, 16:45 and 18:45.',
     I(ZL, UB, '14:12', sp=18, core_to='Biskupice, Obecní úřad'), I(UB, LU, '13:55', sp=17, note='on as 520'), on('520', LU, ZL, sp=19, note='on at once from Luhačovice')), anchor='16:00')

CUR = '520'
line(CUR, [LU, 'Dolní Lhota', ZL],
 'Luhačovice – Dolní Lhota – Zlín. Most buses to Zlín come from Uherský Brod as 190 and are on 190 + 520 (card of 190). This line has the buses from Zlín (17:15) and from Dolní Lhota (14:12, 17:10) to Luhačovice. ' 'Simplified: one plain line every 240.',
 sim('520', 240, 'Every 240, 1 bus: Zlín 13:15, 17:15 to Luhačovice, 44 minutes; Luhačovice 14:45, 18:45 back, 45 minutes. The 17:15 and the 18:45 are real.',
     I(ZL, LU, None, sp=14, knot='Dolní Lhota', knot_at=['17:45'], knot_rt=30), I(LU, ZL, '18:45', sp=21)))

CUR = '521'; UJ = 'Újezd'
ZS = 'Valašské Klobouky, ZŠ'
line(CUR, [ZS, VK, 'Drnovice', UJ, 'Dolní Lhota', LU, UB],
 'Valašské Klobouky – Drnovice – Újezd – Loučka – Dolní Lhota – Luhačovice: Valašské Klobouky 13:40, 14:35, 15:20 (to Loučka) and 18:20, from Luhačovice only to Újezd (14:00, 14:45, 17:28). '
 'At Luhačovice buses run on without a change both ways: Valašské Klobouky 13:40 as 190 to Uherský Brod, and 190 from Uherský Brod 14:15 as 521 to Újezd; the line here does so with every bus. '
 'The 15:20 from Valašské Klobouky really runs on from Loučka as 516 to Slavičín; here everyone changes. '
 'Simplified: one plain line every 120 from and to ZŠ, and the way back runs on from Újezd to Valašské Klobouky.',
 sim('521 + 190', 120, 'Every 120, 2 buses: Valašské Klobouky, ZŠ 12:30, 14:30, 16:30, 18:30 (the bus station 5 minutes later) as 521 to Luhačovice (59 minutes), on at once as 190 through Uherský Brod to Slovácké strojírny (26); Slovácké strojírny 12:09, 14:09, 16:09, 18:09 (Uherský Brod, dopravní terminál 6 minutes later) as 190 to Luhačovice (26), on at once as 521 by Újezd to Valašské Klobouky, ZŠ (57).',
     I(ZS, LU, None, knot=VK, knot_at=['14:35'], knot_rt=5, core_to='Loučka, náves', note='on as 190', **glue(cut(10, ZS, VK), cut(12, VK, LU))), on('190', LU, 'Uherský Brod, Slovácké strojírny', note='on at once from Luhačovice', stops=trip(14, '190')['S'] + ['Uherský Brod, zimní stadion', 'Uherský Brod, Slovácké strojírny'], rt=26),
     as_line('190', I, 'Uherský Brod, Slovácké strojírny', LU, None, knot=UB, knot_at=['14:15'], knot_rt=6, note='on as 521', stops=trip(13, '190')['S'], rt=26), on('521', LU, ZS, note='on at once from Luhačovice', **glue(cut(13, LU, UJ), cut(7, UJ, VK), ([S(VK), S('Valašské Klobouky, poliklinika'), S(ZS)], 4)))), anchor='15:00')

CUR = '535'; ZC, ZV = 'Luhačovice, Zahradní čtvrť', 'Slavičín, ZŠ Vlára'
line(CUR, [ZL, LU, 'Slavičín, Nevšová', SR, SL, VK],
 'Zlín – Bohuslavice – Luhačovice – Petrůvka – Slavičín. All three afternoon buses from Zlín (14:00, 15:50, 18:00) run on from Slavičín as 505 to Valašské Klobouky, passengers stay on; the line here runs the same way back. Between Slavičín and Luhačovice there are more buses. '
 'The 14:15 from Luhačovice, Zahradní čtvrť really runs on from Slavičín as 523 to Divnice and the 15:35 from Luhačovice as 193 to Bojkovice; here everyone changes. '
 'Simplified: the through line is one plain line every 120; the short buses keep their real minutes. More buses Slavičín – Luhačovice – Zlín are on 525 + 193 (card of 525).',
 sim('535 + 505', 120, 'Every 120, 2 buses: Zlín 12:00, 14:00, 16:00, 18:00 as 535 by Luhačovice and Nevšová to Slavičín (66 minutes), on at once as 505 to Valašské Klobouky (35); Valašské Klobouky 13:55, 15:55, 17:55, 19:55 as 505 to Slavičín (35), on at once as 535 to Zlín (65). '
     'The real buses leave Valašské Klobouky at 13:55, 15:25 and 17:35.',
     I(ZL, SR, '14:00', sp=6, core_to=LU, note='on as 505'), on('505', SR, VK, sp=30, note='on at once from Slavičín'),
     as_line('505', I, VK, SR, '13:55', sp=23, note='on as 535'), on('535', SR, ZL, sp=11, note='on at once from Slavičín')),
 sim('535 Luhačovice', 480, 'Luhačovice 12:45, 14:20, 15:35 by Nevšová to Slavičín, Radnice (27 minutes); Slavičín, ZŠ Vlára 13:25, 14:55, 19:05 (Radnice 13:30, 15:00, 19:10) by Nevšová to Luhačovice (30 minutes). 1 bus. '
     'The 14:20 really comes from Zahradní čtvrť; the 15:00 and the 19:10 start at Radnice.',
     X(LU, SR, ['12:45', '14:20', '15:35'], core_to='Slavičín, Luhačovská', sp=20), leg(ZV, LU, None, knot=SR, knot_at=['13:30', '15:00', '19:10'], knot_rt=5, lay=2, only=['13:25', '14:55', '19:05'], **glue(cut(31, ZV, SR), cut(21, SR, LU)))), anchor='15:00')

CUR = '505'; VKZ = 'Valašské Klobouky, železniční stanice'; PV = 'Štítná nad Vláří-Popov, Popov'; STI = 'Štítná nad Vláří-Popov, Štítná'
line(CUR, [VKZ, VK, 'Brumov-Bylnice, MEZ TRIODYN', STI, SR],
 'Valašské Klobouky – Brumov – Štítná – Jestřabí – Slavičín, some buses round Popov, some only to Štítná, Popov or Brumov. The buses that run on to and from Zlín as 535 are on 535 + 505 (card of 535). '
 'Simplified: the other buses are one plain line every 90, and every bus runs round Popov the whole way, from and to Slavičín, Lukšín. The bus has no spare minute: if it runs late, the line needs a second one.',
 sim('505', 90, 'Every 90, 1 bus: Valašské Klobouky, železniční stanice 12:05, 13:35, 15:05, 16:35, 18:05, 19:35 (the bus station 5 minutes later) round Popov to Slavičín, Lukšín, 46 minutes; Slavičín, Lukšín 12:53, 14:23, 15:53, 17:23, 18:53 (Radnice 2 minutes later) back round Popov to železniční stanice, 40 minutes. '
     'The real buses leave the bus station at 12:10, 14:10, 14:45, 16:25 and 17:05 and Slavičín, Radnice at 12:35, 13:00, 14:17 and 17:37; only the 14:10 comes from železniční stanice.',
     I(VKZ, SL, None, knot=VK, knot_at=['12:10'], knot_rt=5, core_to=STI, **glue(cut(25, VKZ, VK), cut(31, VK, SL))), I(SL, VKZ, None, knot=SR, knot_at=['12:55'], knot_rt=2, core_to=STI, stops=[S(SL)] + cut(34, SR, VK)[0] + [S('Valašské Klobouky, závod Igla'), S(VKZ)], rt=2 + cut(34, SR, VK)[1] + 3)), anchor='15:00')

CUR = '525'; BJ, KOC, ZE = 'Bojkovice, železniční stanice', 'Rokytnice, Kochavec, točna', 'Bojkovice, Zeveta'
line(CUR, [ZL, 'Dolní Lhota', SL],
 'Zlín – Dolní Lhota – Petrůvka – Slavičín. In the afternoon the buses only go out from Zlín (12:40, 13:35, 14:45, 16:10, 19:15). '
 'The 13:35 runs on from Slavičín at 14:30 as 193 to Bojkovice, passengers stay on; in the morning and in the evening 193 from Bojkovice runs on as 525 or 535 the other way. The line here does so with every bus: out as 525 and 193, back as 193 and 535 by Luhačovice. '
 'The 11:40 from Zlín really runs on from Slavičín as 505 to Brumov and the 16:10 as 506 to Valašské Klobouky; here everyone changes. '
 'Simplified: one plain line every 120. The 16:10 is on 515 + 525 (card of 515).',
 sim('525 + 193', 120, 'Every 120, 2 buses: Zlín 13:35, 15:35, 17:35, 19:35 as 525 to Slavičín, Lukšín (49 minutes), on at once as 193 round Divnice and by Zeveta to Bojkovice (45); Bojkovice 13:15, 15:15, 17:15, 19:15 as 193 to Slavičín, Radnice (35), on at once as 535 by Nevšová and Luhačovice to Zlín (65).',
     I(ZL, SL, '13:35', sp=12, note='on as 193'), on('193', SL, BJ, sp=25, note='on at once from Slavičín'),
     as_line('193', I, BJ, SR, '15:15', sp=20, note='on as 535'), on('535', SR, ZL, sp=7, note='on at once from Slavičín')), anchor='15:00')

CUR = '515'
line(CUR, [ZL, 'Dolní Lhota', 'Loučka, škola', 'Lipová', SR],
 'Zlín – Dolní Lhota – Slopné – Loučka – Lipová – Slavičín: Slavičín 14:35 and 15:35 to Zlín, Zlín 17:55 to Slavičín, which really runs on as 506 to Valašské Klobouky; here everyone changes. The line here also has the 16:10 from Zlín, a bus of 525.',
 sim('515 + 525', 480, 'Slavičín 14:35 as 515 to Zlín (60 minutes), Zlín 16:10 as 525 back (50), Slavičín 15:35 as 515 to Zlín (55), Zlín 17:55 as 515 back (57). 2 buses, all real departures. Everyone changes at both ends.',
     X(SR, ZL, '14:35', sp=9), as_line('525', X, ZL, SR, '16:10', sp=12), X(SR, ZL, '15:35', sp=11), X(ZL, SR, '17:55', sp=6)))

CUR = '532'; PD, RE, LD = 'Podhradí', 'Luhačovice, Řetechov', 'Ludkovice'
line(CUR, [ZL, LU, PD, RE, LD],
 'Zlín – Bohuslavice – Biskupice – Luhačovice – Pozlovice – Podhradí, and Luhačovice – Řetechov – Ludkovice. '
 'Zlín 16:25 goes on from Luhačovice at 17:05 by Řetechov to Ludkovice and from there as 410 to Zlín, passengers stay on; the round 532 + 410 does so with every bus. The other way, 410 on from Ludkovice as 532, is on 410 + 532 (card of 410). '
 'The 13:10 from Zlín really runs on from Luhačovice as 391 to Bojkovice; here everyone changes. '
 'The 14:30 from Zlín really runs on from Podhradí to Řetechov, and the 15:02 from Podhradí comes from Ludkovice 14:50.',
 sim('532', 480, 'Zlín 12:00, 14:30, 19:00 to Podhradí (52 to 57 minutes); Podhradí 15:02, 17:00, 20:00 to Zlín (52 to 64 minutes). 2 buses, all real departures.',
     X(ZL, PD, ['12:00', '14:30', '19:00'], sp=12, rt=57), X(PD, ZL, ['15:02', '17:00', '20:00'], sp=15, rt=52)),
 sim('532 + 410', 120, 'Every 120, 1 bus: Zlín 12:25, 14:25, 16:25, 18:25 as 532 through Luhačovice (35 minutes later) and Řetechov to Ludkovice (59 minutes), on at once as 410 by Provodov to Zlín (30 minutes). The 16:25 is real.',
     I(ZL, LD, '16:25', core_to=LU, note='on as 410', **glue(cut(26, ZL, LU), cut(20, LU, LD), wait=5)), on('410', LD, ZL, sp=65, note='on at once from Ludkovice')), anchor='16:00')

CUR = '410'; HJ, PR = 'Ludkovice, hájenka', 'Provodov, rozcestí'
line(CUR, [ZL, PR, LD, LU],
 'Zlín – Kudlov – Březůvky – Ludkovice – Luhačovice by two roads: by Provodov and Pradlisko, or the shorter one by Ludkovice, hájenka. '
 'Zlín 16:45 goes on from Ludkovice as 532 by Řetechov to Luhačovice, passengers stay on; the line 410 + 532 does so with every bus. '
 'Simplified: one plain line for each road, and every bus runs the whole way.',
 sim('410', 80, 'By Provodov, every 80, 2 buses: Zlín 13:00, 14:20, 15:40, 17:00, 18:20, 19:40 to Luhačovice, Luhačovice 12:30, 13:50, 15:10, 16:30, 17:50, 19:10 back, 45 minutes each way. The Zlín 13:00, 15:40 and 18:20 and the Luhačovice 12:30 and 13:50 are real.',
     I(ZL, LU, '15:40', sp=16, core_to='Provodov, Březí'), I(LU, ZL, '13:50', sp=61, core_to=PR)),
 sim('410 + 532', 120, 'By hájenka, every 120, 1 bus: Zlín 12:45, 14:45, 16:45, 18:45 as 410 to Ludkovice (25 minutes), on at once as 532 by Řetechov to Luhačovice (22); Luhačovice 13:40, 15:40, 17:40, 19:40 as 410 by hájenka to Zlín, 40 minutes. The Zlín 16:45 and the Luhačovice 15:40 are real.',
     I(ZL, LD, '16:45', sp=60, via=[HJ], note='on as 532'), on('532', LD, LU, sp=17, note='on at once from Ludkovice'), I(LU, ZL, '15:40', sp=9, via=[HJ])), anchor='15:00')

CUR = '411'; PO = 'Provodov, Obecní úřad'
line(CUR, [ZL, 'Želechovice nad Dřevnicí, most', PO, LU],
 'Zlín – Želechovice – Provodov, some buses on to Ludkovice, Pradlisko or Luhačovice: Zlín 13:45, 14:45, 16:35, 18:45, Provodov 12:35, 15:00, 19:20, Luhačovice 13:10. '
 'Simplified: one plain line every 120, and every bus runs to Luhačovice.',
 sim('411', 120, 'Every 120, 1 bus: Zlín 12:45, 14:45, 16:45, 18:45 through the centre of Želechovice to Luhačovice (Provodov 36 minutes later), 58 minutes; Luhačovice 13:50, 15:50, 17:50, 19:50 back (Provodov 20 minutes later), 50 minutes.',
     I(ZL, LU, '14:45', core_to=PO, **glue(cut(14, ZL, 'Ludkovice, Pradlisko, rozcestí Řetechov'), cut(16, 'Ludkovice, Pradlisko, rozcestí Řetechov', LU))), I(LU, ZL, None, sp=13, knot=PO, knot_at=['16:10'], knot_rt=20)), anchor='15:00')

CUR = '522'
line(CUR, [ZC, LU, 'Pozlovice, střed', PD],
 'Luhačovice – Pozlovice – Podhradí, a local line, hourly in the afternoon with gaps, and short trips to Řetechov and Valaška. Podhradí is also on 532.',
 sim('522', 60, 'Every 60, 1 bus: Luhačovice, Zahradní čtvrť :35 to Podhradí, 17 minutes; Podhradí :00 back, 18 minutes. The real buses leave Zahradní čtvrť at 13:32, 14:38, 16:35 and 18:20 and the bus station at 15:40 and 17:40, and Podhradí at 12:00, 13:30, 14:05, 16:00, 18:00 and 19:00.',
     I(ZC, PD, None, sp=31, knot=LU, knot_at=['16:40'], knot_rt=5), I(PD, ZC, '16:00', sp=32, core_to=LU)),
 sim('522 Řetechov', 480, 'Zahradní čtvrť 14:03 to Řetechov (22 minutes), Řetechov 14:27 back to the bus station (15), everyone off, empty to Zahradní čtvrť. 1 bus.',
     X(ZC, RE, '14:03', sp=25), X(RE, LU, '14:27', sp=26), empty(LU, ZC, 3)),
 sim('522 Valaška', 480, 'Podhradí 14:05 through Luhačovice to Valaška (20 minutes), Valaška 14:35 back (25). 1 bus.', X(PD, 'Luhačovice, Valaška', '14:05', sp=24), X('Luhačovice, Valaška', PD, '14:35', sp=27)), anchor='15:00')

CUR = '122'
line(CUR, [LU, VI],
 'Luhačovice – Pozlovice – Dolní Lhota – Zádveřice – Vizovice: Luhačovice 12:15, 13:20, 15:25, Vizovice 12:15, 13:25, 14:25, 16:05. Simplified: one plain line every 120.',
 sim('122', 120, 'Every 120, 1 bus: Luhačovice 13:20, 15:20, 17:20, 19:20 to Vizovice, 29 minutes; Vizovice 12:05, 14:05, 16:05, 18:05 back, 30 minutes. The Luhačovice 13:20 and the Vizovice 16:05 are real.',
     I(LU, VI, '13:20', sp=9, notvia=[VS]), I(VI, LU, '16:05', sp=14, notvia=[VS])))

# ================================================================================================ Valašské Klobouky, Slavičín
CUR = '510'; RZD = S('Vysoké Pole, rozcestí Drnovice'); ROUND = ([RZD, S('Drnovice'), S('Drnovice, škola'), RZD], 6)      # the way round Drnovice of the 14:30 and the 14:15
line(CUR, [ZL, 'Dolní Lhota', 'Vysoké Pole', VK],
 'Zlín – Lípa – Dolní Lhota – Loučka – Újezd – Vysoké Pole – Valašské Klobouky. The buses stay at Valašské Klobouky overnight: eight leave Zlín in the afternoon (12:00, 13:10, 14:10, 14:30, 15:10, 15:40, 16:40, 18:30), four go back (12:50, 14:15, 16:25, 17:05). '
 'Two each way go round by Drnovice (Zlín 14:30 and 18:30, Valašské Klobouky 11:45 and 14:15). '
 'Simplified: one plain line every 60 both ways, and every bus goes round Drnovice.',
 sim('510', 60, 'Every 60, 3 buses: Zlín :10 to Valašské Klobouky, 70 minutes; Valašské Klobouky :25 back, 76 minutes.',
     I(ZL, VK, '15:10', **glue(cut(20, ZL, RZD), ROUND, cut(20, RZD, VK))), I(VK, ZL, '16:25', **glue(cut(21, VK, RZD), ROUND, cut(21, RZD, ZL)))), anchor='15:00')

CUR = '501'; VSE, STD = 'Valašská Senice, konečná', 'Študlov, točna'
line(CUR, [VK, 'Horní Lideč, železniční stanice', STD, VSE],
 'Valašské Klobouky – Horní Lideč – Francova Lhota – Valašská Senice (the timetable valid until 12 June 2027). '
 'The school bus Valašské Klobouky 13:30 by ZŠ and Horní Lideč, škola to Študlov, back 14:05, has no slot; Študlov has the 501 back from Senice and 100 and 102 (Vsetínsko · Valašsko).',
 sim('501', 480, 'Valašské Klobouky 11:10, 15:15 to Valašská Senice (38 minutes); Valašská Senice 13:00, 17:05 back round Študlov (45 minutes; the real 13:00 goes straight). 1 bus. The 11:10 repeats at 19:10, when no bus runs.',
     X(VK, VSE, ['11:10', '15:15'], sp=13), X(VSE, VK, ['13:00', '17:05'], sp=18)))

CUR = '503'; NL = 'Nedašova Lhota, točna'; TK = 'Tichov, Kamenec'
line(CUR, [VK, 'Brumov-Bylnice, MEZ TRIODYN', 'Nedašov, rozcestí', NL],
 'Valašské Klobouky – Brumov – Nedašov – Nedašova Lhota, and as 511 the other way Valašské Klobouky – Smolina – Tichov – Drnovice – Újezd. '
 'At Valašské Klobouky buses run on without a change: 511 from Újezd 14:00 and from Drnovice 14:00 as 503 to Nedašova Lhota, and 503 from Nedašova Lhota 12:33 as 511 to Újezd; the line here does so with every bus. '
 'Some real buses turn at Brumov, Tichov or Drnovice, and some go straight past Nedašov, točna. '
 'Simplified: 503 and 511 are one plain line every 60, and every bus runs the whole way.',
 sim('503 + 511', 60, 'Every 60, 3 buses: Nedašova Lhota :17 as 503 to Valašské Klobouky (35 minutes), on at once as 511 to Újezd, škola (29); Újezd, škola :29 as 511 to Valašské Klobouky (32), on at once as 503 to Nedašova Lhota (34). '
     'The real buses leave Nedašova Lhota at 12:33, 13:23, 14:02, 15:08 (to Brumov), 16:17, 18:02 and 19:20, and Tichov for Valašské Klobouky at 13:13, 14:02, 14:18, 14:54, 17:50 and 19:29.',
     I(NL, VK, '16:17', sp=22, core_to='Brumov-Bylnice, MEZ TRIODYN', note='on as 511'), on('511', VK, 'Újezd, škola', note='on at once from Valašské Klobouky', stops=trip(11, '511')['S'] + ['Újezd, škola'], rt=29),
     as_line('511', I, 'Újezd, škola', VK, '14:29', sp=16, note='on as 503'), on('503', VK, NL, sp=27, note='on at once from Valašské Klobouky')), anchor='15:00')
CUR = '511'; line(CUR, [VK, TK, 'Drnovice', 'Újezd, škola'], 'It is on the card of 503 + 511.')

CUR = '504'; SI = 'Brumov-Bylnice, Sidonie, Kopanice'; MZ = 'Brumov-Bylnice, MEZ TRIODYN'
line(CUR, [VK, MZ, 'Brumov-Bylnice, Sidonie, střed', SI],
 'Valašské Klobouky – Brumov-Bylnice – Svatý Štěpán – Sidonie: Valašské Klobouky 12:05, 13:00, 13:45, 14:45, 18:10, Sidonie 12:55, 13:45, 14:55, 17:00, 19:05 (the last two end at Brumov), Brumov 16:05 to Sidonie. '
 'The 13:45 from Sidonie really runs on from Valašské Klobouky as 502 to Lačnov; here everyone changes. '
 'Simplified: one plain line every 90, and every bus runs the whole way.',
 sim('504', 90, 'Every 90, 1 bus: Valašské Klobouky 12:19, 13:49, 15:19, 16:49, 18:19, 19:49 to Sidonie, Kopanice; Sidonie 13:05, 14:35, 16:05, 17:35, 19:05 back. 42 minutes out, 39 back.',
     I(VK, SI, '13:49', sp=15), I(SI, VK, '19:05', sp=22, core_to=MZ)), anchor='15:00')

CUR = '592'; HLU, BYZ = 'Horní Lideč, u železniční stanice', 'Brumov-Bylnice, železniční stanice'
line(CUR, [HLU, 'Valašské Příkazy, obecní úřad', VKZ, 'Nedašov, rozcestí', BYZ],
 'Buses instead of the S2 trains, until 8 February 2027. Then this line ends and the trains run to Horní Lideč again. '
 'A bus runs every hour between Horní Lideč and Valašské Klobouky, železniční stanice, and every 2 hours one by Valašské Klobouky, autobusová stanice and Nedašov to Brumov-Bylnice, železniční stanice. '
 'At Horní Lideč the real buses meet 101 (Vsetín, Střelná) and 502 (Lačnov), both on Vsetínsko · Valašsko. '
 'At Valašské Klobouky, železniční stanice the hourly ones meet the S2 trains, which really still run from there to Bylnice: train in at :17, bus out at :19, bus in at :35, train out at :38 to :43. '
 'At Bylnice only the 16:27 has a train soon after, Sp5 at 16:40; the buses come at :27 and leave at :36, S5 comes at :53 and leaves at :00. '
 'Simplified: two plain lines, each on the usual minute of the real buses.',
 sim('592', 60, 'Every 60, 2 buses: Valašské Klobouky, železniční stanice :19 to Horní Lideč, 12 minutes; Horní Lideč :22 back, 13 minutes. The real buses leave at :15 to :20 and at :21 to :26.',
     I(VKZ, HLU, '14:19', sp=228), I(HLU, VKZ, '14:22', sp=229)),
 sim('592 Bylnice', 120, 'Every 120, 2 buses: Brumov-Bylnice, železniční stanice 13:36, 15:36, 17:36, 19:36 to Horní Lideč, 43 minutes; Horní Lideč 13:40, 15:40, 17:40, 19:40 back, 47 minutes. All real but the 19:36.',
     I(BYZ, HLU, '13:36', sp=1226), I(HLU, BYZ, '13:40', sp=1225)), anchor='15:00')

CUR = '506'; RU = 'Rudimov, točna'
line(CUR, [VK, 'Vlachovice', 'Bohuslavice nad Vláří, točna', SR, SL],
 'Valašské Klobouky – Vlachovice – Bohuslavice nad Vláří – Slavičín, eight buses each way in the afternoon. '
 'Valašské Klobouky, ZŠ 14:10 runs on from Slavičín as 523 to Rudimov, and the same bus comes back 15:00 as 523 and on as 506 to Valašské Klobouky; passengers stay on both times. '
 'Simplified: one plain line every 60, every bus round Bohuslavice, točna; the bus of the 14:10 keeps its real minutes. The bus of the hourly line has no spare minute: if it runs late, the line needs a second one.',
 sim('506', 60, 'Every 60, 1 bus: Valašské Klobouky :05 to Slavičín, Lukšín, 27 minutes; Slavičín, Lukšín :34 back, 29 minutes. The real buses leave at uneven minutes: Valašské Klobouky 12:05, 12:45, 13:20, 14:55, 15:25, 16:30, 18:10, Slavičín 12:38, 13:11, 13:50, 14:35, 16:25, 17:10, 19:02.',
     I(VK, SL, '12:05', sp=29), I(SL, VK, None, sp=40, knot=SR, knot_at=['14:37'], knot_rt=3)),
 sim('506 + 523', 480, 'Valašské Klobouky, ZŠ 14:10 as 506 to Slavičín, Lukšín (37 minutes), on at once as 523 to Rudimov (10); Rudimov 15:00 as 523 to Slavičín (9), on at once as 506 to Valašské Klobouky, železniční stanice (28); everyone off, empty to ZŠ. 1 bus.',
     X('Valašské Klobouky, ZŠ', SL, '14:10', sp=23, note='on as 523'), on('523', SL, RU, sp=39, note='on at once from Slavičín') , as_line('523', X, RU, SL, '15:00', sp=40, note='on as 506'),
     on('506', SL, 'Valašské Klobouky, železniční stanice', sp=28, note='on at once from Slavičín'), empty('Valašské Klobouky, železniční stanice', 'Valašské Klobouky, ZŠ', 5)), anchor='15:00')

CUR = '523'; DI = 'Slavičín, Divnice'
line(CUR, [SR, SL, RU, DI],
 'Local buses in Slavičín, to Rudimov and to Divnice. The 14:48 to Rudimov and the 15:00 back are on 506 + 523 (card of 506). ' 'The school bus ZŠ Vlára 12:40 – Nevšová – Slavičín is not typed: 535 stops at both.',
 sim('523', 480, 'Slavičín, Radnice 11:58, 13:40, 19:08 (Lukšín 12:00, 13:42, 19:10) to Rudimov, točna (10 to 12 minutes); Rudimov 12:15, 13:50, 19:25 back to Radnice (10 to 11 minutes). 1 bus; at 13:50 it turns in the same minute, as in the timetable. The real 19:10 starts at Lukšín and the 13:50 back ends there.',
     leg(SR, RU, None, sp=33, knot=SL, knot_at=['12:00', '13:42', '19:10'], knot_rt=2, lay=2, only=['11:58', '13:40', '19:08']), X(RU, SR, ['12:15', '13:50', '19:25'], sp=34, lay=0, core_to='Slavičín, Luhačovská')),
 sim('523 Divnice', 480, 'Slavičín, Lukšín 12:05, 14:00, 14:50 (Radnice 2 minutes later) to Divnice, Divnice 12:20, 14:20, 15:20 back to Lukšín. 10 minutes each way, 1 bus. The real 14:20 and 15:20 end at Radnice.',
     X(SL, DI, ['12:05', '14:00', '14:50'], sp=16), X(DI, SL, ['12:20', '14:20', '15:20'], sp=25, core_to=SR)))

CUR = '516'; LN = 'Loučka, náves'
line(CUR, [SR, 'Lipová', LN, UJ],
 'Slavičín – Lipová – Haluzice – Loučka – Újezd: Slavičín 12:00, 13:55, 14:58, 16:05 (to Lipová) and 19:05, Újezd 12:50 and 14:22, Loučka 15:55, Lipová 16:15. '
 'The 12:50 from Újezd really runs on from Slavičín as 525 to Dolní Lhota (13:15); this onward trip has no slot. The 16:15 from Lipová really runs on as 506 to Valašské Klobouky; here everyone changes. '
 'Simplified: one plain line every 90, and every bus runs the whole way.',
 sim('516', 90, 'Every 90, 1 bus: Slavičín, Radnice 12:00, 13:30, 15:00, 16:30, 18:00, 19:30 to Újezd, 22 minutes; Újezd 12:50, 14:20, 15:50, 17:20, 18:50 back by Slavičín, Lukšín to Radnice, 26 minutes.',
     I(SR, UJ, '12:00', sp=9, core_to='Lipová'), I(UJ, SR, None, knot=LN, knot_at=['15:55'], knot_rt=5, core_to='Lipová', **glue(cut(6, UJ, 'Slavičín, U kostela'), ([S('Slavičín, U kostela'), S(SL), S(SR)], 4)))), anchor='15:00')

CUR = '193'; HO_ = 'Hostětín, obecní úřad'
line(CUR, [SL, SR, 'Rokytnice, Obecní dům', 'Šanov', 'Pitín', BJ],
 'Slavičín – Rokytnice – Šanov – Pitín – Bojkovice, about hourly; two buses from Slavičín go up to Rokytnice, Kochavec on the way, most of the others by Bojkovice, Zeveta and two of them round Divnice. '
 'Simplified: two plain lines every 120 in turn, together a bus every hour each way. The one by Divnice and Zeveta runs on from and to Zlín: 525 + 193 (card of 525).',
 sim('193 Kochavec', 120, 'Every 120, 1 bus: Slavičín, Lukšín 13:10, 15:10, 17:10, 19:10 by Kochavec to Bojkovice, 50 minutes; Bojkovice 12:15, 14:15, 16:15, 18:15 back, 40 minutes. The real buses by Kochavec leave at 13:40 and 15:10.',
     I(SL, BJ, '15:10', sp=59, core_to='Pitín'), I(BJ, SL, '14:15', sp=60, core_to=SR)),
 sim('193 Hostětín', 480, 'Bojkovice, Zeveta 13:45 to Hostětín, obecní úřad (11 minutes), 13:58 back to Bojkovice, železniční stanice (12), everyone off, empty to Zeveta. 1 bus.',
     X(ZE, HO_, '13:45', sp=58), X(HO_, BJ, '13:58', sp=57), empty(BJ, ZE, 5)), anchor='15:00')

# ================================================================================================ coaches
CUR = '000435'; CKR = 'Český Krumlov, autobusové nádraží'
line(CUR, [ZL, KM, 'Brno, Benešova třída, hotel GRAND', 'Třebíč, autobusové nádraží', CKR],
 'Coach (FlixBus) Zlín – Kroměříž – Brno – Třebíč – Telč – Jindřichův Hradec – Třeboň – České Budějovice – Český Krumlov – München, once a day each way, every day. Only its part in Czechia is typed.',
 sim('000435', 480, 'Zlín 7:30 to Český Krumlov, Český Krumlov 12:35 back, about 6 hours each way. 3 coaches.',
     X(ZL, CKR, '7:30', sp=1), X(CKR, ZL, '12:35', sp=2), window=['7:00', '13:00']))

CUR = '001735'; SH = 'Starý Hrozenkov, celnice'
line(CUR, [ZL, LU, UB, SH],
 'Coach Zlín – Luhačovice – Uherský Brod – Starý Hrozenkov – Trenčín, every day, typed to its last stop in Czechia. Zlín 8:20, 12:20, 16:20, from the border 10:10, 12:10, 16:10; the 6:50 from Uherský Brod and the 19:10 from the border to Uherský Brod have no slot.',
 sim('001735', 240, 'Every 240, 2 coaches: Zlín 12:20, 16:20 to Starý Hrozenkov, celnice, 89 minutes; Starý Hrozenkov 12:10, 16:10 back, 90 minutes. All real but the evening repeats.',
     I(ZL, SH, '16:20', sp=7), I(SH, ZL, '16:10', sp=6), window=['12:00', '18:00']))

CUR = '820811'; HU = 'Hulín, náměstí'
line(CUR, [BR, 'Kroměříž, Milíčovo náměstí', HU, 'Otrokovice, náměstí', ZL],
 'Coach Brno – Kroměříž – Hulín – Otrokovice – Zlín – Vizovice – Vsetín, Monday–Friday. It is 811 between Brno and Hulín and 380 between Hulín and Vsetín; the coach runs through and passengers stay on. '
 'The real 12:00 from Brno ends in Zlín, and one coach to Brno starts there at 14:10. The 17:00 runs by Holešov instead of Otrokovice. The extra Friday pair Nový Jičín – Brno is typed on the card of 144 + 380 (Kroměřížsko). On Sunday one coach runs each way (Vsetín 14:35, Brno 18:25); it has no slot.',
 sim('380 + 811', 480, 'Brno 12:00, 14:40, 17:00 to Vsetín, 143 minutes; Vsetín 5:50, 7:35, 13:15 back, 155 minutes. 4 coaches. The 13:15 is set for the coach that leaves Zlín at 14:10.',
     X(BR, HU, ['12:00', '14:40', '17:00'], sp=4, note='on as 380'), on('721380', HU, VS, sp=3, note='on at once from Hulín', rt=82),
     as_line('721380', X, VS, HU, ['5:50', '7:35', '13:15'], sp=2, note='on as 811', only=['5:50', '7:35']), on('820811', HU, BR, note='on at once from Hulín', sp=1, rt=68), window=['12:00', '17:30']))
CUR = '721380'; line(CUR, [HU, ZL, VS], 'It is on the card of 380 + 811.')

CUR = '820823'; BG = 'Brno, Benešova třída, hotel GRAND'
line(CUR, [ZL, KM, BG], 'Coach (FlixBus) Zlín – Kroměříž – Brno, Benešova třída, once a day each way, every day: Zlín 5:50, Brno 14:50.',
 sim('820823', 360, 'Every 360, 1 coach: Zlín 5:50, 11:50, 17:50, Brno 8:50, 14:50, 20:50, about 100 minutes each way. The 5:50 and the 14:50 are real.',
     I(ZL, BG, '5:50', sp=1), I(BG, ZL, '14:50', sp=2), window=['14:30', '16:30']))

CUR = '823955'
line(CUR, [ZL, KM, BR],
 'Coach Zlín – Kroměříž – Brno, hourly on workdays: Zlín :05, Brno :15; at weekends about every two hours. Two of the hours are coaches of another carrier: Zlín 9:05 (822955) and Brno 16:15 (824955). '
 'The Zlín 8:00 (823952, Monday–Friday) goes by Fryšták, Holešov, Hulín and Vyškov; it has no slot of its own, the 8:05 here goes straight.',
 sim('823955', 60, 'Every 60, 4 coaches: Zlín :05 to Brno, 90 minutes; Brno :15 back, 92 minutes. No real coach at Zlín 14:05 and 19:05 and Brno 12:15.',
     leg(ZL, BR, 5, lines=['823955', '822955'], sp=13, lay=2), leg(BR, ZL, 15, lines=['823955', '824955'], sp=12, lay=2), window=['15:00', '17:00']))
CUR = '822955'; line(CUR, [ZL, BR], 'It is on the card of 823955.')
CUR = '824955'; line(CUR, [BR, ZL], 'It is on the card of 823955.')
CUR = '823952'; line(CUR, [ZL, BR], 'It is on the card of 823955.')

CUR = '822990'
line(CUR, [BR, UH, UB, LU],
 'Coach Brno – Uherské Hradiště – Uherský Brod (– Luhačovice), every day, on Saturday and Sunday only a few. In the afternoon most coaches go out from Brno (12:30 to Uherské Hradiště, 13:30, 14:30, 16:30 and 19:45 to Uherský Brod), only two come back (Luhačovice 12:40 and 16:35). '
 'The 12:30 from Brno really ends at Uherské Hradiště and runs on as 350 to Uherský Brod; here it goes straight to Uherský Brod as 990. '
 'Simplified: one plain line every 120; with the coaches to Valašské Klobouky (824990) a coach leaves Brno every hour.',
 sim('822990', 120, 'Every 120, 2 coaches: Brno 12:30, 14:30, 16:30, 18:30 to Uherský Brod, 113 minutes; Uherský Brod 12:40, 14:40, 16:40, 18:40 back, 105 minutes.',
     I(BR, UB, '14:30', sp=58, core_to=UH), I(UB, BR, '16:40', sp=59)), anchor='15:00')

CUR = '824990'
line(CUR, [BR, UH, UB, LU, VK],
 'Coach Brno – Uherské Hradiště – Luhačovice – Slavičín – Valašské Klobouky, every day. In the afternoon Brno 15:30 and 18:40 to Valašské Klobouky (the 11:20 arrives at 14:29) and Luhačovice 15:05 to Brno. '
 'Simplified: one plain line every 120 the whole way, in the hours between the coaches of 822990.',
 sim('824990', 120, 'Every 120, 3 coaches: Brno 13:30, 15:30, 17:30, 19:30 to Valašské Klobouky, 180 minutes; Valašské Klobouky 12:32, 14:32, 16:32, 18:32 back (Luhačovice 46 minutes later), 176 minutes.',
     I(BR, VK, '15:30', sp=6), I(VK, BR, None, knot=LU, knot_at=['15:18'], knot_rt=46, **glue(cut(3, VK, LU), cut(9, LU, BR)))), anchor='15:00')

CUR = '823971'; OV = 'Ostrava, Moravská Ostrava, Náměstí Republiky'
line(CUR, [ZL, VI, VS, 'Valašské Meziříčí, autobusová stanice', 'Nový Jičín, autobusové nádraží', OV],
 'Coach (ARRIVA) Zlín – Vizovice – Vsetín – Valašské Meziříčí – Nový Jičín – Příbor – Ostrava, Monday–Friday: Zlín 4:25, 5:30, 11:00, Ostrava 9:40 and 15:55; on Sunday two trips. The other coaches of 971 are on the card of 827971.',
 sim('823971', 480, 'Zlín 11:00 to Ostrava, Ostrava 15:55 back, about 171 minutes each way. 1 coach.', X(ZL, OV, '11:00', sp=5), X(OV, ZL, '15:55', sp=4), window=['10:30', '19:00']))

CUR = '827971'; VMZ, NJ = 'Valašské Meziříčí, autobusová stanice', 'Nový Jičín, autobusové nádraží'
line(CUR, [ZL, VS, VMZ, NJ, OV],
 'Coach (Transdev) Zlín – Vsetín – Valašské Meziříčí – Nový Jičín – Ostrava, Monday–Friday and four trips on Sunday: Zlín 6:45 and 14:05, Ostrava 12:00 and 18:15 (to Vsetín), and short trips between Valašské Meziříčí and Nový Jičín. The Zlín 9:00 to Nový Jičín has no slot. '
 'Simplified: the 18:15 skips three stops in Krhová (it calls at Krhová, točna) and Rožnovská and u nemocnice at Valašské Meziříčí and runs on from Vsetín to Zlín, and the Zlín 6:45 leaves at 6:52.',
 sim('827971', 480, 'Zlín 6:52, 14:05 to Ostrava, 173 minutes; Ostrava 12:00, 18:15 back, 170 minutes. 2 coaches.',
     leg(ZL, OV, ['6:52', '14:05'], sp=73, only=['6:45', '14:05'], lay=2), X(OV, ZL, ['12:00', '18:15'], sp=72, core_to=VS), window=['6:30', '21:30']),
 sim('827971 Nový Jičín', 480, 'Valašské Meziříčí 14:10 to Nový Jičín, Nový Jičín 15:45 back, 27 minutes each way. 1 coach.', X(VMZ, NJ, '14:10', sp=83), X(NJ, VMZ, '15:45', sp=82), window=['14:00', '17:00']))

CUR = '823975'
line(CUR, [OV, NJ, VMZ, VS, VI, LU], 'Coach (ARRIVA) Ostrava – Frýdek-Místek – Nový Jičín – Valašské Meziříčí – Vsetín – Vizovice – Luhačovice, Monday–Friday, one way only: Ostrava 8:25.',
 sim('823975', 480, 'Ostrava 8:25 to Luhačovice (180 minutes), everyone off, empty back. 1 coach.', X(OV, LU, '8:25', sp=72), empty(LU, OV, 180), window=['8:00', '12:00']))

CUR = '823995'
line(CUR, [ZL, UH, 'Koryčany, náměstí', BR], 'Coach Zlín – Uherské Hradiště – Buchlovice – Koryčany – Brno, every day: Zlín 13:30, Brno 17:30; more trips and other times on Saturday and Sunday.',
 sim('823995', 480, 'Zlín 13:30 to Brno (165 minutes), Brno 17:30 back (135). 1 coach.', X(ZL, BR, '13:30', sp=7), X(BR, ZL, '17:30', sp=8), window=['13:00', '20:00']))

exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read())
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

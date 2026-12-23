"""The line designs of the Uherskohradišťsko page: config.json -> lines (every card, every Simutrans line), unmodelled, coverage_exceptions, network_state.
Designed by hand on 22 Dec 2026 (timetable of Tue 15 Dec 2026; the coaches 801 and 59 of Fri 18 Dec) with the simplified-card, real-frequency, spacing and run-on rules of 18 to
22 Dec 2026; the reasoning is in method-check-2026-12-22.md, every run-on in through-links.tsv. None of these lines is built in the game.
Run by scripts/run.py after 02_timetable (it reads the day's trips). Stop names are found by substring among the line's own stops, so a renamed stop stops the run.

One Simutrans line = one pair of ends, two rows. Four or more trips each way: a plain interval with at least the real number of departures 12:00-20:00, minutes bent.
Three or fewer, and shift, factory and school trips: every 480 with the real departures. Run-ons (passengers stay on) are joined where the pair links twice or more
12:00-20:00, where one part has no other line, or where the join is clean.
Helpers: R = a timed row (its stops and running time come from the real trip `sp`, or from several trips one after another), T = the same bus runs straight on as the next
trip or line (no time), E = an empty run. `core` = the stop up to which a real trip must run to be listed on the row (short trips count as departures of the road)."""
import collections, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
TR = lib.load('trips.json')
for tr in TR.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = collections.OrderedDict(); CUR = None
ALL = {s for tr in TR.values() for t in tr for s in t['S']}
def S(key, L=None):
    pool = sorted({s for t in TR[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    if len(hit) != 1: hit = [s for s in pool if s.endswith(key)] or hit
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def seg(L, sp, fr, to):
    """stops and minutes of trip sp of L, from its first call at fr to its last call at to"""
    t = next(t for t in TR[L] if t['sp'] == sp); i = t['S'].index(fr); j = len(t['S']) - 1 - t['S'][::-1].index(to); assert i < j, (L, sp, fr, to)
    return t['S'][i:j + 1], t['times'][j] - t['times'][i]
def road(L, sp, fr, to):
    """sp: a trip number, or [(line, trip, from, to), ...]: pieces of real trips one after another"""
    if isinstance(sp, int): return seg(L, sp, fr, to)
    st, rt = [], 0
    for l, n, a, b in sp:
        s, r = seg(l, n, S(a, l), S(b, l)); assert not st or st[-1] == s[0], (L, st[-1], s[0]); st += s[1:] if st else s; rt += r
    assert st[0] == fr and st[-1] == to, (L, fr, to, st[0], st[-1]); return st, rt
def R(fr, to, at, sp, line=None, core=None, rt=None, lay=2, exact=None, **k):
    L = line or CUR; a = S(fr, L); b = S(to, L); at = at if isinstance(at, list) else [at]
    st, r = road(L, sp, a, b); d = dict(fr=a, to=b, at=at, lines=[L], stops=st, rt=rt or r, lay=lay)
    if core: d['core_to'] = S(core, L)
    if exact: d['only'] = list(at)
    for x in ('via', 'notvia'):
        if x in k: d[x] = [S(v, L) for v in k[x]]
    return d
def T(line, fr, to, sp, rt=None):
    a = S(fr, line); b = S(to, line); st, r = road(line, sp, a, b)
    return dict(fr=a, to=b, lines=[line], untimed=True, stops=st, rt=rt or r, note='the same bus runs straight on')
def E(fr, to, rt):
    assert fr in ALL and to in ALL, (fr, to); return dict(fr=fr, to=to, untimed=True, stops=[fr, to], rt=rt, note='empty, no passengers')
def sim(name, every, why, *legs, window=None):
    last = [CUR]
    for g in legs:
        if g.get('note', '').startswith('empty'): g['lines'] = list(last)          # an empty run keeps the number of the trip before it
        last = g['lines']
        if every == 480 and not g.get('untimed'): g['only'] = list(g['at'])        # an exact row lists only the real trips at its own minutes
    return dict(name=name, every=every, legs=list(legs), why=why, window=window or (['12:00', '20:00'] if every == 480 else ['13:00', '19:00']))
def line(L, core, note, *sims):
    k = []
    for x in core:
        try: k.append(S(x, L))
        except AssertionError: assert x in ALL, (L, 'core', x); k.append(x)
    LINES[L] = dict(core=k, note=note, sim=list(sims))

UH, UB, SMZ = 'Uherské Hradiště, autobusové nádraží', 'Uherský Brod, dopravní terminál', 'Staré Město, železniční stanice'

# ================================================================================================ MHD Uherské Hradiště
CUR = '805301'; STE, VYC = 'Štěpnice, Za Alejí', 'Východ Derflanská'
line(CUR, [STE, UH, 'Na Rybníku', VYC],
 'Every 30 minutes, as in the timetable: Štěpnice :14 and :44, Východ :18 and :48. The game line makes the loop by the Mařatice cemetery on every trip. In reality about half the buses do; the others leave Východ at :21 and :51. This is the diversion timetable valid until 31 January 2027 (the stop Východ Větrná is closed); in the regular one the buses turn at Východ Rudy Kubíčka and at the cemetery.',
 sim('MHD Uherské Hradiště 1', 30, '2 buses.', R(STE, VYC, 14, 33), R(VYC, STE, 18, 38)))

CUR = '805303'; SMOZ, NR = 'Staré Město, obchodní zóna', 'Uherské Hradiště, Na Rybníku'
line(CUR, [SMOZ, UH, NR],
 'Every 30 minutes, as in the timetable: Staré Město, obchodní zóna :01 and :31, Na Rybníku :05 and :35. In reality the 16:05 and 16:35 from Na Rybníku leave at 16:12 and 16:42, and run from the bus station to the shopping zone as line 10.',
 sim('MHD Uherské Hradiště 3', 30, '2 buses.', R(SMOZ, NR, 1, 17), R(NR, SMOZ, 5, 22, core=UH)))

CUR = '805304'; JAR, ZAH = 'Jarošov, náves', 'Štěpnice, Zahrádky'
line(CUR, [JAR, 'Na Rybníku', 'Štěpnice, Za Alejí'],
 'Every 30 minutes, as in the timetable: Jarošov :25 and :55, Štěpnice, Za Alejí :02 and :32. At Štěpnice everyone gets off at Zahrádky and the bus goes on empty round the estate to Za Alejí. At Jarošov it leaves in the minute it arrives.',
 sim('MHD Uherské Hradiště 4', 30, '2 buses.', R(JAR, ZAH, 25, 24, core='Štěpnice, Za Alejí', lay=0), E('Uherské Hradiště, Štěpnice, Zahrádky', 'Uherské Hradiště, Štěpnice, Za Alejí', 3), R('Štěpnice, Za Alejí', JAR, 2, 25)))

CUR = '805305'
line(CUR, [UH, JAR], 'Every 30 minutes, as in the timetable: bus station :27 and :57, Jarošov :07 and :37. At Jarošov the bus leaves in the minute it arrives.',
 sim('MHD Uherské Hradiště 5', 30, '1 bus.', R(UH, JAR, 27, 27), R(JAR, UH, 7, 68, lay=0)))

CUR = '805306'; NEM, MIK = 'Uherské Hradiště, nemocnice', 'Míkovice, Na Příkopě'
line(CUR, [NEM, UH, MIK], 'Every 30 minutes, as in the timetable: nemocnice :00 and :30, Míkovice :05 and :35.',
 sim('MHD Uherské Hradiště 6', 30, '2 buses.', R(NEM, MIK, 0, 27, lay=1), R(MIK, NEM, 5, 30, core=UH)))

CUR = '805314'; LET = 'Kunovice, Let'; LOU = 'Jarošov, Louky'
line(CUR, [JAR, 'Východ Derflanská', LET],
 'The shift line of the Let factory at Kunovice: one trip there before the morning shift (Jarošov 5:10) and one back after it (Let 14:43). The game repeats both every 8 hours.',
 sim('MHD Uherské Hradiště 14', 480, '1 bus: Jarošov 5:10 (and 13:10, 21:10) to Let, Let 14:43 back; everyone gets off at Jarošov, Louky.',
     R(JAR, LET, '5:10', 1), R(LET, LOU, '14:43', 2), E('Uherské Hradiště, Jarošov, Louky', 'Uherské Hradiště, Jarošov, náves', 2)))

# ================================================================================================ Staré Město and the west
CUR = '300'; PET, SAD = 'Kunovice, Petříkovec', 'Uherské Hradiště, Sady, střed'
line(CUR, [SMZ, 'Uherské Hradiště, železniční stanice', 'Kunovice, Na Rynku', PET, SAD],
 'Every 30 minutes, as in the timetable: from the Staré Město station :05 to Kunovice, Petříkovec (back :50) and :35 through Kunovice to Sady (back :12). In reality the :35 goes to Petříkovec too from 17:35 on and no bus runs to Sady any more (the last one leaves Sady at 17:12), so the evening trips to Sady are extra here. Petříkovec has 8 buses each way instead of 11: its real 12:20, 18:20 and 19:20 back are missing.',
 sim('300', 60, '3 buses, each runs to Petříkovec and to Sady in turn, so the Staré Město station is twice in the schedule.',
     R(SMZ, PET, 5, 34), R(PET, SMZ, 50, 37), R(SMZ, SAD, 35, 36), R(SAD, SMZ, 12, 39)))

CUR = '371'; VEN = 'Velehrad, náměstí'
line(CUR, [UH, 'Staré Město, Velehradská', VEN],
 'Uherské Hradiště – Staré Město – Velehrad, two trips each way; more buses go there as 375. The 18:00 from Uherské Hradiště to the Staré Město station (in reality the bus that comes as 356 from Hluk at 17:57) and the 12:05 and 18:10 back are not typed: 300, 361, 365, 366 and 375 run there all day.',
 sim('371', 480, '1 bus. Out by Modrá, as the 15:10; the real 13:25 goes straight.', R(UH, VEN, ['13:25', '15:10'], 11), R(VEN, UH, ['13:50', '15:33'], 18)))

CUR = '374'; JAL = 'Jalubí'
line(CUR, [UH, 'Staré Město, náměstí Velké Moravy', 'Staré Město, Tovární', JAL, 'Kunovice, Let'],
 'Uherské Hradiště – Staré Město – Jalubí. The buses take two roads through Staré Město, by Velehradská or by the railway station and Tovární, and some come from the Let factory at Kunovice. Simplified: the real buses leave at uneven minutes; here each road has a bus every 90 minutes, so Jalubí has one every 30 to 60 minutes.',
 sim('374', 90, '1 bus, by Velehradská.', R(UH, JAL, '13:25', 31, core='Staré Město, Jalubská', via=['Staré Město, Velehradská']), R(JAL, UH, '14:35', 28, core='Staré Město, Jalubská', via=['Staré Město, Velehradská'])),
 sim('374 Tovární', 90, '1 bus, by the Staré Město station and Tovární.', R(UH, JAL, '12:28', 29, notvia=['Staré Město, Velehradská']), R(JAL, UH, '12:06', 40, core=SMZ)),
 sim('374 Let', 480, '1 bus on the real trips from and to Kunovice, Let. The 14:00 from Jalubí really ends at the bus station, and the 16:55 from Let stands for the 17:10 from there.',
     R(LET, JAL, ['13:25', '14:45', '16:55'], 27, rt=33), R(JAL, LET, ['12:53', '14:00', '15:50'], 24)))

CUR = '375'; SAL = 'Salaš, točna'
line(CUR, [UH, SMZ, VEN, SAL],
 'Uherské Hradiště – Staré Město – Velehrad – Modrá – Salaš. Simplified: the real buses run about once an hour at uneven minutes, here every 60.',
 sim('375', 60, '2 buses.', R(UH, SAL, 30, 33), R(SAL, UH, 30, 38)))

CUR = '376'; KUD = 'Kudlovice, Dolina, hájenka'
line(CUR, [UH, 'Babice, hřbitov', KUD],
 'Uherské Hradiště – Huštěnovice – Babice – Kudlovice. Simplified: the real buses leave at uneven minutes and four of them run only between Babice and Kudlovice or Babice and Uherské Hradiště; here every 80 all the way.',
 sim('376', 80, '1 bus.', R(UH, KUD, '13:15', 21, core='Babice'), R(KUD, UH, '12:50', 22, core='Babice, hřbitov')))

CUR = '377'; JAN = 'Jankovice, horní konec'
line(CUR, [UH, 'Huštěnovice, rozcestí', 'Traplice, škola', JAN],
 'Uherské Hradiště – Huštěnovice – Traplice – Košíky – Jankovice. Simplified: the real buses run at uneven minutes, seven out and five back between 12:00 and 20:00; here every 60.',
 sim('377', 60, '2 buses.', R(UH, JAN, 20, 19), R(JAN, UH, 56, 24)))

CUR = '361'; BUC, CHA = 'Buchlovice, náměstí', 'Břestek, Chabaně'
line(CUR, [UH, SMZ, 'Břestek, obecní úřad', BUC],
 'Uherské Hradiště – Staré Město – Zlechov – Tupesy – Břestek – Buchlovice. Simplified: the real buses leave at uneven minutes, here every 60. The buses round by Břestek, Chabaně have a line of their own; the 15:35 from Uherské Hradiště and the 15:00 from Buchlovice run on as 360 or come from it (card 360). '
 'The real 13:30 also calls at Břestek, dědina.',
 sim('361', 60, '1 bus.', R(UH, BUC, 25, 35, notvia=[CHA]), R(BUC, UH, 57, 44)),
 sim('361 Chabaně', 480, '1 bus. Out by Břestek, Chabaně; back by Břestek, dědina, as the 12:50 (the real 15:40 goes straight, 8 minutes quicker).', R(UH, BUC, ['14:30', '16:15'], 33), R(BUC, UH, ['12:50', '15:40'], 32)))

CUR = '360'; STR = 'Střílky, náměstí'; STU = 'Stupava, náves'
line(CUR, [UH, BUC, 'Staré Hutě, horní zastávka', 'Koryčany, náměstí', STR],
 'Uherské Hradiště – Buchlovice – Stupava – Koryčany – Střílky. Two buses change number at Buchlovice and passengers stay on: the 14:25 from Střílky runs on at 15:00 as 361, and the 15:35 of 361 from Uherské Hradiště runs on at 16:02 as 360. '
 'The short round to Buchlovice (14:50, back 15:20) is not typed: 361 runs there every hour.',
 sim('360 + 361', 480, '1 bus on the real afternoon. The 12:15 from Střílky and the 13:00 from Uherské Hradiště are typed 5 minutes early and 5 minutes late, so that one bus is enough; the 16:02 really ends at Stupava, here it goes on to Střílky.',
     R(UH, STR, '13:05', 5), R(STR, BUC, '14:25', 8), T('361', BUC, UH, 38), R(UH, BUC, '15:35', 31, line='361'),
     T('360', BUC, STR, [('360', 7, BUC, STU), ('360', 5, STU, STR)]), R(STR, UH, '12:10', 6)))

CUR = '365'; ORE, TUC = 'Ořechov', 'Tučapy, hřiště'
line(CUR, [UH, SMZ, 'Kostelany nad Moravou', 'Polešovice, u kina', ORE],
 'Uherské Hradiště – Staré Město – Kostelany – Nedakonice – Polešovice – Ořechov, out round by Tučapy as most real buses go, back straight. At Ořechov the bus turns and passengers may stay on. Simplified: the real buses leave at uneven minutes and some run only to Kostelany or Polešovice; here every 40 all the way.',
 sim('365', 40, '2 buses.', R(UH, ORE, '12:29', 47, core='Polešovice, u kina'), R(ORE, UH, '12:30', 46, core='Polešovice, u kina')))

CUR = '366'; OSV = 'Osvětimany'
line(CUR, [UH, SMZ, 'Boršice, Obecní úřad', OSV],
 'Uherské Hradiště – Staré Město – Zlechov – Boršice – Stříbrnice – Medlovice – Osvětimany, round by Újezdec as most real buses go. Simplified: the real buses leave at uneven minutes, here every 40. Hostějov has a line of its own: the 12:35 and 13:05 from Osvětimany and the 15:35 from Uherské Hradiště, the 13:05 typed at 13:55.',
 sim('366', 40, '2 buses.', R(UH, OSV, '12:00', 37), R(OSV, UH, '12:00', 38)),
 sim('366 Hostějov', 480, '1 bus on the three real trips through Hostějov. The real 13:05 leaves at 13:55, because the same bus first comes back empty from Uherské Hradiště.',
     R(OSV, UH, '12:35', 28), E(UH, OSV, 26), R(OSV, UH, '13:55', 30), R(UH, OSV, '15:35', 31)))

# ================================================================================================ to Zlín, Otrokovice and Bílovice
CUR = '180'; ZL, BIL, BT = 'Zlín, autobusové nádraží', 'Bílovice', 'Bílovice, točna'
line(CUR, [UH, 'Bílovice, Včelary', 'Březolupy, zámek', ZL],
 'Uherské Hradiště – Bílovice – Březolupy – Bohuslavice – Březnice – Zlín. In reality the 19:00 from Zlín ends at Bílovice and runs on as 185 round by Mistřice to Uherské Hradiště (19:35), without a change. '
 'Simplified: the real buses leave at uneven minutes, nine from Uherské Hradiště and fourteen from Zlín between 12:00 and 20:00; here every 30.',
 sim('180', 30, '4 buses.', R(UH, ZL, 10, 31), R(ZL, UH, 10, 40, core='Bílovice, Včelary')))

CUR = '181'; NAP = 'Napajedla, autobusová stanice'
line(CUR, [UH, 'Topolná', NAP, 'Zlín, Malenovice, ZPS', ZL],
 'Uherské Hradiště – Topolná – Napajedla – Zlín-Malenovice – Zlín, two trips each way. In reality the 12:15 out and the 14:15 back also go round by Mistřice, where 185 runs.',
 sim('181', 480, '2 buses.', R(UH, ZL, ['12:15', '14:30'], 11), R(ZL, UH, ['12:55', '14:15'], 14)))

CUR = '185'; OB, OZ = 'Otrokovice, Baťov, autobusové nádraží', 'Otrokovice, železniční stanice'
line(CUR, [UH, 'Mistřice, Javorovec', 'Topolná', 'Napajedla, spořitelna', OB],
 'Uherské Hradiště – Mistřice – Topolná – Napajedla – Otrokovice, both ways round by Mistřice, Javorovec. More buses run between Bílovice and Otrokovice: they change number at Bílovice and are on the cards 382 and 385. '
 'In reality the 17:30 of 165 from Kroměříž runs on from Otrokovice as the 18:05 of this line, without a change. Simplified: the real buses leave at uneven minutes, here every 80.',
 sim('185', 80, '2 buses, out by the Otrokovice station, where the real 14:45 ends.', R(UH, OB, '12:15', [('185', 19, UH, 'Napajedla, spořitelna'), ('185', 9, 'Napajedla, spořitelna', OB)], core='Topolná'), R(OB, UH, '12:20', [('185', 18, OB, 'Mistřice, dolní konec'), ('185', 14, 'Mistřice, dolní konec', UH)], core='Topolná')))

CUR = '385'; VO, CAS = 'Velký Ořechov, autobusová stanice', 'Částkov, střed'
line(CUR, [BIL, CAS, VO, OB],
 'Velký Ořechov – Částkov – Nedachlebice – Bílovice. At Bílovice every bus changes number and passengers stay on: it runs on to Otrokovice as 185 and comes back as 185 (in reality the 12:52 and 16:05 from Velký Ořechov and the 14:15 from Otrokovice; two more come back on the line 382 + 185, card 382). '
 'In reality the 11:55 of 381 from Uherské Hradiště runs on from Bílovice as 385 (12:13), and the 16:20 of 192 from Uherský Brod from Velký Ořechov as the 16:45 to Bílovice, without a change. '
 'Simplified: the real buses leave at uneven minutes and some run only between Bílovice and Částkov; here every 120 all the way.',
 sim('385 + 185', 120, '1 bus: Velký Ořechov – Bílovice as 385, on to Otrokovice by the teplárna as 185, and back. In reality the bus stands 4 to 8 minutes at Bílovice.',
     R(VO, BIL, '12:52', 22, core=CAS), T('185', BIL, OB, 35), R(OB, BIL, '13:56', 34, line='185'), T('385', BIL, VO, 13)))

CUR = '380'; ZLA = 'Zlámanec'
line(CUR, [UH, 'Bílovice, Včelary', 'Březolupy, zámek', ZLA],
 'Uherské Hradiště – Bílovice – Březolupy – Svárov – Zlámanec; at Zlámanec the bus turns and passengers may stay on. Simplified: the real buses leave at uneven minutes and four of them run only between Bílovice and Zlámanec (the 12:30 also calls at Březolupy, škola); here every 80 all the way.',
 sim('380', 80, '1 bus.', R(UH, ZLA, '12:05', 11), R(ZLA, UH, '12:48', 14, core='Březolupy, zámek')))

CUR = '381'
line(CUR, [UH, 'Mistřice, rozcestí', 'Nedachlebice', CAS, ZLA],
 'Uherské Hradiště – Bílovice – Nedachlebice – Částkov – Zlámanec. In reality the 11:55 from Uherské Hradiště runs on from Bílovice as 385 to Velký Ořechov (12:13), without a change; one bus of this number comes from the 382 (card 382). '
 'Simplified: the real trips leave at uneven minutes and most run only a part of the road; here every 120 all the way, back by Částkov as the 19:05 (the 14:20 goes straight).',
 sim('381', 120, '1 bus.', R(UH, ZLA, '13:32', [('381', 19, UH, BT), ('381', 21, BT, ZLA)], core='Bílovice, Včelary'), R(ZLA, UH, '12:20', [('381', 38, ZLA, BIL), ('381', 28, BIL, UH)], core='Nedachlebice')))

CUR = '382'; PAS = 'Pašovice, Obecní úřad'
line(CUR, [UB, 'Prakšice, Obecní úřad', PAS, CAS, BIL, UH, OZ],
 'Uherský Brod – Prakšice – Pašovice – Částkov – Bílovice. Its buses change number at Bílovice and passengers stay on: the 13:25 from Uherský Brod runs on as 381 to Uherské Hradiště, the 15:05 and the 18:10 from Pašovice as 185 to Otrokovice. The real 15:05 ends at the Otrokovice station and the 16:17 starts there; here every bus runs on to Baťov, both ways by the station.',
 sim('382 + 381', 480, '1 bus: Uherský Brod 13:25 as 382 to Bílovice, on as 381 round by Mistřice to Uherské Hradiště, back as 382 at 15:00 and 17:25. The 16:05 from Uherský Brod is only there to bring the bus back for the 17:25, which really ends at Pašovice.',
     R(UB, BT, ['13:25', '16:05'], 4), T('381', BT, UH, 26), R(UH, UB, ['15:00', '17:25'], 7)),
 sim('382 + 185', 480, '1 bus: Uherský Brod 15:05 and 17:55 (Pašovice 18:10, where the real trip starts) as 382 to Bílovice, on as 185 to Otrokovice, Baťov; back 16:10 (the station 16:17) and 19:05 as 185, on from Bílovice as 385 to Velký Ořechov; empty to Uherský Brod.',
     R(UB, BIL, ['15:05', '17:55'], 54), T('185', BIL, OB, 9, rt=29), R(OB, BIL, ['16:10', '19:05'], 24, line='185'), T('385', BIL, VO, 51), E(VO, UB, 25)))

# ================================================================================================ Kunovice, Hluk, Veselí and Uherský Brod
CUR = '350'
line(CUR, [UH, 'Veletiny, kaplička', 'Hradčovice, Obecní úřad', UB],
 'Uherské Hradiště – Kunovice – Veletiny – Hradčovice – Uherský Brod. In reality the 14:05 is the 990 from Brno (12:30) running on, and from Uherský Brod it runs on as 190 to Luhačovice (14:45), without a change. The 13:42 from Popovice to Uherské Hradiště is not typed (351 runs there).',
 sim('350', 480, '1 bus: Uherské Hradiště 14:05 and 19:05, Uherský Brod 15:00 back. The 13:05 from Uherský Brod is the real 5:05.', R(UH, UB, ['14:05', '19:05'], 9), R(UB, UH, ['5:05', '15:00'], 12)))

CUR = '351'; VLH, POP = 'Vlčnov, horní konec', 'Popovice'
line(CUR, [UH, POP, 'Veletiny, křižovatka', 'Vlčnov, křižovatka', VLH, UB],
 'Uherské Hradiště – Kunovice – Vlčnov, with a few buses on to Uherský Brod and short trips to Popovice. Between Uherský Brod and Vlčnov its buses change number with 353 (card 353). In reality the 15:50 goes on from Vlčnov to Dolní Němčí and from there as 355 to Boršice u Blatnice, without a change. '
 'Simplified: the real buses to Vlčnov leave at uneven minutes, here every 90, by Popovice both ways. Of the real afternoon buses only the 18:15 goes that way; the others run straight, up to 8 minutes quicker. The 16:15 from Uherský Brod to Vlčnov, Araver and the 12:15 from Podolí, U žlebu to Popovice are not typed.',
 sim('351', 90, '1 bus.', R(UH, VLH, '12:00', 29), R(VLH, UH, '12:49', 2)),
 sim('351 Uherský Brod', 480, '1 bus: Uherské Hradiště 13:08 and 15:05, Uherský Brod 14:20 back. The 17:05 from Uherský Brod is the real 9:05.', R(UH, UB, ['13:08', '15:05'], 65), R(UB, UH, ['9:05', '14:20'], 60)),
 sim('351 + 356', 480, '1 bus: Uherské Hradiště to Popovice, on to the Let factory at Kunovice at 14:25 and 15:30, back to Uherské Hradiště as 356 at 14:40, 15:45 and 16:45. The third trip to Popovice is 12 minutes after the real 15:50, and the 16:29 from Popovice brings the bus to Let for the 16:45. At Let everyone gets off.',
     R(UH, POP, ['13:55', '15:00', '16:02'], 21), R(POP, LET, ['14:25', '15:30', '16:29'], 28, lay=1), R(LET, UH, ['14:40', '15:45', '16:45'], 48, line='356', lay=0)))

CUR = '353'; VEL, VLS, VLK, HLH = 'Veletiny, křižovatka', 'Vlčnov, sokolovna', 'Vlčnov, křižovatka', 'Hluk, hostinec'
line(CUR, [UB, 'Hradčovice, Obecní úřad', VEL, VLK, VLS, HLH],
 'Uherský Brod – Hradčovice – Veletiny – Vlčnov, and Uherský Brod – Vlčnov – Hluk. Four buses go round and change number between 353 and 351, passengers stay on: Uherský Brod 14:15 and 17:15 by Veletiny to Vlčnov and back straight, 13:35 and 14:45 the other way round. '
 'In reality the 14:15 is the 192 from Prakšická (14:00) and the 14:50 the 340 from Korytná (14:20), without a change. Simplified: the other trips to Veletiny and Vlčnov leave at uneven minutes, here every 60.',
 sim('353', 60, '1 bus.', R(UB, VLS, 46, 26, core=VEL, notvia=[HLH]), R(VLS, UB, 20, 17, core='Hradčovice, Obecní úřad')),
 sim('353 + 351', 480, '1 bus on the four real rounds; the 14:45 is typed 2 minutes late, because the round before comes in at that minute.',
     R(UB, VLK, ['14:15', '17:15'], 20), T('351', VLK, UB, 63), R(UB, VEL, ['13:35', '14:47'], 62, line='351'), T('353', VEL, UB, 25)),
 sim('353 Hluk', 480, '1 bus: Uherský Brod 12:25 and 15:03, Hluk 13:02. The 15:45 from Hluk only brings the bus back; the real 14:27 and 15:27 are on the line 346 + 353 (card 346).', R(UB, HLH, ['12:25', '15:03'], 14), R(HLH, UB, ['13:02', '15:45'], 15)))

CUR = '346'
line(CUR, [UB, 'Nivnice, u váhy', 'Dolní Němčí, náměstí', HLH],
 'Uherský Brod – Nivnice – Dolní Němčí – Hluk. At Hluk the 13:55 runs on as 353 by Vlčnov back to Uherský Brod, passengers stay on. The 15:56 from Hluk to Dolní Němčí is the 356 from Uherské Hradiště (15:25) running on; it is not typed, 352 and 355 run there.',
 sim('346 + 353', 480, '1 bus: Uherský Brod 13:55 as 346 to Hluk, on as 353 (14:27) back to Uherský Brod. The second round is typed 11 minutes after the real 14:45, so that the same bus can run it; it leaves Hluk at 15:26, for the real 15:27 of 353.', R(UB, HLH, ['13:55', '14:56'], 3), T('353', HLH, UB, 23)))

CUR = '352'; STK = 'Strání, Květná'
line(CUR, [UH, HLH, 'Dolní Němčí, náměstí', STK],
 'Uherské Hradiště – Kunovice – Hluk – Dolní Němčí – Slavkov – Strání. In reality the 11:30 from Strání runs on from Hluk as 356 by Ostrožská Lhota (12:02), and the 19:50 too. Simplified: the real buses leave at uneven minutes and half of them run only to Hluk or Dolní Němčí; here every 80 all the way.',
 sim('352', 80, '2 buses.', R(UH, STK, '13:10', 51, core=HLH), R(STK, UH, '12:05', 12)))

CUR = '355'; BOR, SKO = 'Boršice u Blatnice, pošta', 'Dolní Němčí, škola'
line(CUR, [UH, HLH, 'Dolní Němčí, náměstí', 'Horní Němčí, točna', BOR],
 'Uherské Hradiště – Kunovice – Hluk – Dolní Němčí – Slavkov – Boršice u Blatnice, out round by Horní Němčí as every second real bus goes, back straight. Simplified: the real buses leave at uneven minutes and two end at Horní Němčí; here every 60 to Boršice. The 18:23 from Horní Němčí back to Uherské Hradiště is not typed (345 and 352 run there).',
 sim('355', 60, '2 buses.', R(UH, BOR, 22, 33, core='Dolní Němčí, náměstí'), R(BOR, UH, 20, 40)),
 sim('355 škola', 480, '1 bus on the two trips of the school at Dolní Němčí.', R(BOR, SKO, '13:30', 30), R(SKO, BOR, '13:53', 23)))

CUR = '356'; HLA = 'Hluk, Autopal'; OL = 'Ostrožská Lhota, Jednota'
line(CUR, [UH, LET, OL, HLA],
 'Uherské Hradiště – Kunovice – Ostrožská Nová Ves – Ostrožská Lhota – Hluk. In reality the 15:25 runs on from Hluk as 346 to Dolní Němčí (15:56), the 15:00 turns at Ostrožská Lhota and ends at Ostrožská Nová Ves, and the 17:16 from Hluk runs on as 371 to the Staré Město station (18:00), without a change. '
 'Simplified: the real buses leave at uneven minutes and some turn at Ostrožská Lhota; here every 60 to the Autopal factory at Hluk, back at :10 as the real 14:10 after the shift. Two real buses also call at the Let factory at Kunovice (the 14:25 from Uherské Hradiště at 14:40, the 17:16 from Hluk at 17:45); they are the only afternoon rides between Let and Ostrožská Nová Ves, Ostrožská Lhota and Hluk, here with a change at Kunovice. The other buses to and from the Let factory at Kunovice are 356 Let here, 351 + 356 (card 351) and 374 Let (card 374).',
 sim('356', 60, '2 buses.', R(UH, HLA, 10, 17, core='Ostrožská Lhota, Obecní úřad'), R(HLA, UH, 10, 24, core='Kunovice, škola')),
 sim('356 Let', 480, '1 bus.', R(UH, LET, ['12:50', '13:35'], 47), R(LET, UH, ['13:10', '14:20'], 46)))

CUR = '956'; VES, UO = 'Veselí nad Moravou, železniční stanice', 'Uherský Ostroh, náměstí'
line(CUR, [UH, 'Kunovice, Na Rynku', UO, VES],
 'Uherské Hradiště – Kunovice – Ostrožská Nová Ves – Uherský Ostroh – Veselí nad Moravou. Simplified: the real buses run about once an hour (from Veselí at :25), and two more only to Uherský Ostroh; here every 40 all the way.',
 sim('956', 40, '2 buses.', R(UH, VES, '12:40', 31), R(VES, UH, '12:41', 34)))

CUR = '900'; SH, KY, KH, KN, KZ, NEM_ = 'Staré Hutě, Obecní úřad', 'Kyjov, autobusová stanice', 'Koryčany, u hřiště', 'Koryčany, náměstí', 'Koryčany, závod', 'Nemotice, železniční stanice'
line(CUR, [SH, 'Koryčany, náměstí', 'Mouchnice', KY],
 'Staré Hutě – Stupava – Koryčany – Kyjov (Z-Group bus). Simplified: the real buses leave at uneven minutes; here every 120 all the way, and every 90 between Koryčany and Kyjov.',
 sim('900', 120, '1 bus.', R(SH, KY, '13:30', 23), R(KY, SH, '12:35', 26)),
 sim('900 Koryčany', 90, '1 bus. In reality some of these buses start or end at Koryčany, náměstí.', R(KH, KY, '14:03', 25), R(KY, KH, '14:45', 24, core=KN)),
 sim('900 Nemotice', 480, '1 bus: the only trip of the afternoon to Mouchnice and Nemotice, from the Koryčany factory at 15:08; back at 15:24 to Koryčany, náměstí, then empty to the factory.', R(KZ, NEM_, '15:08', 29), R(NEM_, KN, '15:24', 30), E(KN, KZ, 2)))

# ================================================================================================ Uherský Brod
CUR = '320'; UJZ, HAV = 'Uherský Brod, Újezdec, železniční stanice', 'Uherský Brod, Havřice'
line(CUR, [UJZ, 'Uherský Brod, Obchodní', UB, HAV],
 'Uherský Brod: Újezdec station – town centre – bus terminal – Havřice. Simplified: the real buses leave at uneven minutes and some run only between Újezdec and the terminal; here every 60 all the way.',
 sim('320', 60, '1 bus.', R(UJZ, HAV, 49, 37, core=UB), R(HAV, UJZ, 25, 30)))

CUR = '321'; SSU = 'Uherský Brod, Slovácké strojírny'
line(CUR, [UB, 'Uherský Brod, poliklinika', 'Uherský Brod, Obchodní', SSU],
 'Uherský Brod: bus terminal – poliklinika – Osvoboditelů – Neradice – Slovácké strojírny and back the same way, for the shifts of the factory. In reality the 14:38 from the factory is the 345 from Horní Němčí (14:13), without a change. '
 'Simplified: the real buses leave the factory at 13:43, 14:38 and 15:35, bring people there at 13:05, and between them run loops from the terminal through the same streets (15:05, 16:15, 18:15); here every 60. The bus leaves the factory at :41, 3 minutes after the real 14:38, 2 minutes before the 13:43 and 6 after the 15:35.',
 sim('321', 60, '1 bus.', R(UB, SSU, 5, 15), R(SSU, UB, 41, 20)))

CUR = '323'
line(CUR, [UB, 'Uherský Brod, sídliště Olšava', 'Uherský Brod, Na Chmelnici'],
 'Two loops through Uherský Brod: 323 by Na Chmelnici and Dům kultury to sídliště Olšava, 322 the other way round. One bus runs them in turn; at the terminal everyone gets off.',
 sim('323 + 322', 480, '1 bus: 323 at 13:00, 322 at 13:30, 323 at 14:05 and 15:05. The 15:05 really ends at sídliště Olšava, two stops before the terminal.',
     R(UB, UB, '13:00', 5, lay=0), R(UB, UB, '13:30', 9, line='322', lay=0), R(UB, UB, '14:05', 7), R(UB, UB, '15:05', 5)))

CUR = '330'; VYS, SHK, VAP = 'Vyškovec', 'Starý Hrozenkov, kulturní dům', 'Vápenice, točna'
line(CUR, [UB, 'Bánov, náměstí', 'Komňa, Nový dvůr', SHK, VYS, VAP],
 'Uherský Brod – Bánov – Bystřice pod Lopeníkem – Komňa – Starý Hrozenkov – Vyškovec. Vápenice has a shuttle from Starý Hrozenkov. Simplified: the real buses leave at uneven minutes and some end at Starý Hrozenkov, where 397 goes on to Vyškovec; here every 80, all to Vyškovec. '
 'In reality the 15:00 from Uherský Brod goes to Vápenice and the 18:15 comes from there, without a change; the 18:30 and the 19:10 of 331 also call at Suchá Loz (from there to Bystřice change at Bánov).',
 sim('330', 80, '1 bus.', R(UB, VYS, '12:12', 33, core='Vápenice, Losky'), R(VYS, UB, '12:51', 28)),
 sim('330 Vápenice', 480, '1 bus: Starý Hrozenkov – Vápenice, točna at the real times. The 18:17 back is really the 18:15 from Vápenice, Obecní úřad.', R(SHK, VAP, ['12:38', '15:33', '18:10'], 29), R(VAP, SHK, ['12:47', '15:40', '18:17'], 26, rt=6)))

CUR = '331'; OLS = 'Březová, Olšovec'
line(CUR, [UB, 'Bánov, náměstí', 'Lopeník, Obecní úřad', OLS],
 'Uherský Brod – Bánov – Bystřice pod Lopeníkem – Lopeník – Březová. In reality the 14:08 from Bystřice runs on from Březová as 341 to Uherský Brod (14:25), without a change. Simplified: the real buses leave at uneven minutes and some run only between Bystřice and Březová; here every 80 all the way.',
 sim('331', 80, '1 bus.', R(UB, OLS, '12:25', 17), R(OLS, UB, '13:10', 22, core='Lopeník, Obecní úřad')))

CUR = '341'
line(CUR, [UB, 'Nivnice, škola', 'Suchá Loz, Volenov, dětský tábor', OLS],
 'Uherský Brod – Nivnice – Volenov – Březová, the only buses by Březová, Důbrava and the Volenov camp. In reality the 14:25 from Březová is the 331 from Bystřice (14:08), without a change.',
 sim('341', 480, '1 bus: Březová 13:10 and 14:26 (1 minute after the real one), Uherský Brod 15:00 back. The 13:49 from Uherský Brod only takes the bus back for the 14:26.', R(UB, OLS, ['13:49', '15:00'], 13), R(OLS, UB, ['13:10', '14:26'], 14)))

CUR = '333'; SLZ = 'Suchá Loz'
line(CUR, [UB, 'Bánov, náměstí', SLZ, 'Suchá Loz, Volenov', 'Nivnice, škola'],
 'Uherský Brod – Bánov – Suchá Loz. Most buses go out as 333, turn at Volenov and come back the same way as 343; three go all the way round by Nivnice, 333 one way and 343 the other. In reality the 11:45 from Bánov runs on from Uherský Brod as 192 to Zlín (12:20), without a change. '
 'Simplified: the real buses to Suchá Loz leave at uneven minutes and some run only a part of the road; here every 60. The second round by Nivnice as 343 (14:15) is not typed.',
 sim('333 + 343', 60, '1 bus: out as 333, back as 343.', R(UB, 'Suchá Loz, Volenov', 5, 23, core='Bánov, náměstí'), R('Suchá Loz, Volenov', UB, 35, 21, line='343', core='Bánov, náměstí')),
 sim('333 + 343 Nivnice', 480, '1 bus on two real rounds: 13:55 as 333 by Bánov, Suchá Loz and Nivnice; 15:45 as 343 the other way (the real one ends at Bánov).', R(UB, UB, '13:55', 19), R(UB, UB, '15:45', 11, line='343')))

CUR = '340'; KOR = 'Korytná, horní konec'
line(CUR, [UB, 'Nivnice, škola', KOR, STK],
 'Uherský Brod – Nivnice – Korytná – Strání. In reality the 14:20 from Korytná runs on from Uherský Brod as 353 to Vlčnov (14:50), without a change. Simplified: the real buses leave at uneven minutes and most turn at Korytná; here every 40, all to Strání.',
 sim('340', 40, '2 buses.', R(UB, STK, '12:40', 29, core=KOR), R(STK, UB, '12:00', 30)))

CUR = '342'
line(CUR, [UB, 'Nivnice, u váhy', 'Slavkov, křižovatka', STK],
 'Uherský Brod – Nivnice – Slavkov – Horní Němčí – Strání. Simplified: the real buses leave at uneven minutes, here every 90.',
 sim('342', 90, '1 bus.', R(UB, STK, '12:00', 7), R(STK, UB, '12:42', 14)))

CUR = '345'; HN, SLK = 'Horní Němčí, točna', 'Slavkov, křižovatka'
line(CUR, [UB, 'Nivnice, u váhy', 'Dolní Němčí, náměstí', SLK, HN],
 'Uherský Brod – Nivnice – Dolní Němčí – Slavkov – Horní Němčí. In reality the 14:13 from Horní Němčí ends at Slovácké strojírny in Uherský Brod and runs on as 321 (14:38), without a change. Simplified: the real buses leave at uneven minutes, here every 80.',
 sim('345', 80, '1 bus.', R(UB, HN, '13:10', 19), R(HN, UB, '12:30', 20, core=SLK)))

CUR = '390'; RUD, BZE, BZS, SUM, NEZ = 'Rudice, točna', 'Bojkovice, Zeveta', 'Bojkovice, železniční stanice', 'Šumice, škola', 'Nezdenice, železniční stanice'
line(CUR, [UB, SUM, RUD, NEZ, BZE],
 'Uherský Brod – Šumice – Rudice – Nezdenice – Bojkovice. In reality the 15:03 from Rudice runs on from the Bojkovice station as 397 to Bzová (15:25), without a change. Simplified: most real buses run only a part of the road, and one each way skips Rudice (Uherský Brod 13:35, Bojkovice 14:20); here every 120 all the way by Rudice.',
 sim('390', 120, '1 bus. At Rudice it goes straight on.', R(UB, BZE, '13:05', [('390', 15, UB, RUD), ('390', 33, RUD, BZE)], core=SUM), R(BZE, UB, '12:01', [('390', 36, BZE, RUD), ('390', 16, RUD, UB)], core='Nezdenice, pohostinství Jednota')))

# ================================================================================================ Bojkovice
CUR = '391'; LUH = 'Luhačovice, autobusová stanice'
line(CUR, [BZE, 'Bojkovice, Přečkovice', LUH],
 'Bojkovice – Přečkovice – Luhačovice (the regional line; coach 391 Praha – Uherský Brod has its own card). In reality some buses run on at Luhačovice under another number, passengers stay on: the 13:40 runs on as 520 to Zlín (14:15), the 13:50 from Luhačovice is the 532 from Zlín (13:10) and the 15:40 the 190 from Zlín (15:00). '
 'Simplified: the real buses leave at uneven minutes and one turns at Přečkovice; here every 90.',
 sim('391', 90, '1 bus.', R(BZE, LUH, '12:41', 11, core='Bojkovice, Přečkovice'), R(LUH, BZE, '12:10', 8, core='Bojkovice, železniční stanice')))

CUR = '395'; KOM, HRI = 'Komňa, točna', 'Vyškovec, Hribovny, točna'
line(CUR, [BZE, KOM, 'Bystřice pod Lopeníkem, Kopánky', HRI],
 'Bojkovice – Komňa, and on by Kopánky to Vyškovec, Hribovny. In reality the 15:38 from Komňa runs on from the Bojkovice station as 193 to Slavičín (15:50), without a change. Simplified: the real buses to Komňa leave at uneven minutes, here every 80.',
 sim('395', 80, '1 bus.', R(BZE, KOM, '12:10', 15), R(KOM, BZE, '12:55', 26, core='Bojkovice, sokolovna')),
 sim('395 Hribovny', 480, '1 bus on the real trips. The 15:05 from Bojkovice is at Komňa at 15:20, where the real trip starts; the 19:34 is the real 11:34.', R(BZE, HRI, ['11:34', '15:05', '16:28'], 21), R(HRI, BZE, ['12:07', '15:40', '17:00'], 24, lay=1)))

CUR = '397'; ZIT, BZV = 'Žítková, rekreační středisko', 'Bojkovice, Bzová, střed'
line(CUR, [BZE, BZS, BZV, ZIT, SHK],
 'Bojkovice – Bzová – Žítková – Starý Hrozenkov, and short trips to Bzová. The trips Starý Hrozenkov – Vyškovec are on 330. In reality the 18:05 from Žítková runs on from the Bojkovice station as 391 to Luhačovice (18:40), and the 15:25 to Bzová is the 390 from Rudice, without a change. '
 'Simplified: the real buses to Žítková leave at uneven minutes and most turn there; here every 90 between the Bojkovice station and Starý Hrozenkov. The real 14:30 to Starý Hrozenkov starts at the Zeveta factory and the 13:00 back ends there; here Zeveta has buses to Bzová, where you change.',
 sim('397', 90, '1 bus.', R(BZS, SHK, '13:12', [('397', 19, BZS, ZIT), ('397', 15, ZIT, SHK)], core=ZIT), R(SHK, BZS, '12:27', 20)),
 sim('397 Bzová', 480, '1 bus on the real trips. The 15:21 from Zeveta is the real 15:25 from the station.', R(BZE, BZV, ['13:00', '13:40', '15:21'], 11), R(BZV, BZE, ['13:15', '14:00', '15:37'], 12, lay=1)))

# ================================================================================================ coaches
CUR = '000391'; PRA, BRN = 'Praha, ÚAN Florenc', 'Brno, Benešova tř.hotel GRAND'
line(CUR, [UB, UH, BRN, PRA],
 'FlixBus Praha – Brno – Uherské Hradiště – Uherský Brod – Trenčín, once a day; the part in Slovakia is not modelled. Two more trips of this number pass through between Praha, Brno and Trenčín without a stop in this area and are not typed: Praha 12:05 (on Fridays and Sundays 10:05 instead) and Brno 20:10 to Praha.',
 sim('Coach 391', 480, '2 coaches: Uherský Brod 8:40, Praha 14:35. The game repeats them every 8 hours, so a coach also leaves Uherský Brod at 0:40 and 16:40 and Praha at 6:35 and 22:35.', R(UB, PRA, '8:40', next(t['sp'] for t in TR['000391'] if t['S'][0] == UB)), R(PRA, UB, '14:35', 5), window=['8:00', '16:00']))
CUR = '800801'; BOJ = 'Bojkovice, obchodní dům'
line(CUR, [BOJ, UB, UH, BRN],
 'Coaches of BOBOSPED between Bojkovice, Uherský Brod, Uherské Hradiště and Brno. They do not run every day: here are the trips of a Friday. On Mondays one leaves Bojkovice at 5:30 and Brno at 14:30 (to Uherský Brod); on Sundays Bojkovice at 16:15 and Brno at 17:15, 18:15 and 19:15. '
 'Coach 59 (Trenčín – Brno, Fridays and Sundays) leaves Uherský Brod in the same minute as the 15:00 of 801, most likely as one coach; the part in Slovakia is not modelled.',
 sim('Coach 801', 480, '1 coach: Uherský Brod 12:50, Brno 15:00 to Bojkovice, then empty to Uherský Brod. The game repeats it every 8 hours, so it also leaves Uherský Brod at 4:50 and 20:50 and Brno at 7:00 and 23:00.',
     R(UB, BRN, '12:50', 7), R(BRN, BOJ, '15:00', 14), E(BOJ, UB, 20), window=['12:00', '18:00']),
 sim('Coach 59 + 801', 480, '1 coach: Brno 10:40 as 59 to Uherský Brod (12:15, in reality on to Trenčín and back), Uherský Brod 15:00 to Brno as 59 and 801. The game repeats it every 8 hours, so it also leaves Brno at 2:40 and 18:40 and Uherský Brod at 7:00 and 23:00.',
     R(BRN, UB, '10:40', 6, line='000059', rt=95), R(UB, BRN, '15:00', 9), window=['10:00', '17:00']))

# ================================================================================================ output
c['lines'] = LINES
c['unmodelled'] = {
 '805302': 'mostly an evening line (Štěpnice – Míkovice). Its afternoon trips (Štěpnice 12:39, 13:49, 18:44 and 19:50, Míkovice 19:25) run on the roads of lines 1 and 6, which have a bus every 30 minutes; it has no stop of its own.',
 '805310': 'two trips, bus station 16:25 and 16:55 to the shopping zone at Staré Město, run by the buses of line 3; on the line 3 they are the 16:05 and 16:35 from Na Rybníku.',
 '805315': 'shift trips between Jarošov and Míkovice, in the afternoon only Jarošov 14:07; its road is on lines 4, 3 and 6 and it has no stop of its own.',
 '175': 'Uherské Hradiště – Babice – Napajedla – Otrokovice – Kroměříž runs only in the morning, at midday and at night: no trip starts between the 11:00 from Kroměříž and the 21:00 from Uherské Hradiště. Its road is on 165 and 170 (page Zlínsko) and 265 (page Kroměřížsko).',
 '000260': 'Ivano-Frankivsk – Brno – Praha – Plzeň – Frankfurt has no stop in this area (it only crosses the border at Starý Hrozenkov); it is left out on Brno: buses too, because no coach has been recorded on it for over a year.',
 '800804': 'Uherský Brod – Luhačovice – Zlín – Ostrava runs on Sundays only (Uherský Brod 15:35, back 20:55).',
 '000059': 'on the card of coach 801.',
 '805316': 'one trip a day, Štěpnice 5:05 to Kunovice, Let; its stops are on lines 1, 14 and 300.',
 '322': 'on the card of 323: one bus runs both loops in turn.',
 '343': 'on the card of 333: the same bus, out as 333 and back as 343.'}
SINGLE = 'only one or two afternoon trips call there; the stops on both sides are on the line.'
c['coverage_exceptions'] = {k: v for k, v in {
 'Uherský Brod, Močidla': 'one afternoon trip of 320 (15:50) calls there; 190 to Luhačovice (page Zlínsko) stops there too.',
 'Bánov, Obecní úřad': SINGLE, 'Buchlovice, Zahrady': SINGLE, 'Staré Město, Bratří Mrštíků': SINGLE, 'Bojkovice, Fučíkova čtvrť': SINGLE,
 'Kostelany nad Moravou, rozcestí 0.5': 'the crossroads stop of a few 365 buses that do not go through the village; Kostelany nad Moravou is on the line.',
 'Polešovice, škola': 'the school stop of four afternoon trips of 365; the stops on both sides are on the line.',
 'Otrokovice, Štěrkoviště': 'the 12:40 of 185 from Uherské Hradiště goes one stop further, to Štěrkoviště, and the 13:50 starts there; buses of the pages Zlín and Zlínsko stop there all day.',
 'Starý Hrozenkov, celnice': 'only the 15:54 from Vyškovec turns off to the old customs house; with it 330 would need a second bus.'}.items()}
c['network_state'] = [
 ['in', 'MHD Uherské Hradiště 1 and 2: diversion timetable 13 Dec 2026 – 31 Jan 2027', 'Modelled as it runs. The buses skip Uherské Hradiště, Východ Větrná.'],
 ['in', 'Timetables valid from 13 December 2026', 'Every other line runs its regular timetable.']]
c['owner_checks'] = []                                     # written by scripts/06_checks.py from the finished schedule
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

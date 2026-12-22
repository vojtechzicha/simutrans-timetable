"""The line designs of the Šumpersko · Jesenicko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand from the real trips of Tue 15 Dec 2026 (kb/rules/bus-sheets.md "Simplified cards"): a line = one pair of ends = two rows, a plain interval where 4 or more trips
run each way, the real minutes every 480 where it is 3 or fewer; the reasoning is in method-check-2026-12-22.md.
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
hm = lambda m: '%d:%02d' % (m // 60, m % 60); tm = lib.tmin
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def C(key):
    """a core point: a stop of the line, or (on a joint card) the exact name of a stop of the line it runs on as"""
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def trip(key, L=None):
    """a real trip by its first departure: '16:10', or '13:45>Olšany' / 'Vidnava<14:00' where two leave in the same minute (the text is in its last / first stop)"""
    a, _, h = key.rpartition('<'); h, _, end = h.partition('>'); hit = [t for t in T[L or CUR] if t['dep'] == tm(h) and end in t['S'][-1] and a in t['S'][0]]
    assert len(hit) == 1, (L or CUR, key, [(t['sp'], t['S'][0], t['S'][-1]) for t in hit]); return hit[0]
def part(sp, fr=None, to=None, L=None, late=False, first=False):
    """the stops of one real trip, fr to to (its first call at fr, or its last one with late=True, and its last call at to, or the first one after fr with first=True), with the minutes from fr"""
    t = trip(sp, L); f = S(fr, L) if fr else t['S'][0]; o = S(to, L) if to else t['S'][-1]
    j = len(t['S']) - 1 - t['S'][::-1].index(o); i = j - 1 - t['S'][:j][::-1].index(f) if late else t['S'].index(f); j = t['S'].index(o, i + 1) if first else j; assert j > i, (L or CUR, sp, f, o)
    return t['S'][i:j + 1], [x - t['times'][i] for x in t['times'][i:j + 1]]
def road(*parts, stand=0):
    """real trips one after the other on one road: each part starts at the stop where the one before it ends (stand = minutes there)"""
    st, mi = list(parts[0][0]), list(parts[0][1])
    for s, m in parts[1:]:
        assert s[0] == st[-1], (CUR, st[-1], s[0])
        b = mi[-1] + stand; mi += [b + x for x in m[1:]]; st += s[1:]
    return st, mi
def go(fr, to, at, rd, knot=None, core_to=None, lay=2, L=None, **k):
    """one typed row: at = its slot(s) at fr ('H:MM'), rd = the road (stops, minutes) of a real trip. knot = a stop on the way where the real trips are read (some start later on the
    road); core_to = the stop a trip must reach to count (some end earlier). lay = the shortest turn before this row."""
    st, mi = rd; f, o = C(fr), C(to); assert st[0] == f and st[-1] == o, (CUR, f, o, st[0], st[-1])
    at = [at] if isinstance(at, str) else list(at); d = dict(fr=f, to=o, stops=st, rt=mi[-1], lay=lay)
    if knot:
        kn = C(knot); kr = mi[st.index(kn, 1)]; d.update(knot=kn, knot_rt=kr, knot_at=[hm(tm(x) + kr) for x in at])
    else: d['at'] = at
    if core_to: d['core_to'] = C(core_to)
    if L: d['lines'] = [L]
    for x in ('via', 'notvia'):
        if x in k: k[x] = [C(v) for v in k[x]]
    d.update(k); return d
def real(fr, to, sps, rd=None, lay=2, L=None, also=(), **k):
    """one typed row on the real minutes of the trips sps (their call at fr); rd = the road, default the first trip's own"""
    f = S(fr, L); at = [hm(trip(sp, L)['times'][trip(sp, L)['S'].index(f)]) for sp in sps] + list(also)
    return go(fr, to, at, rd or part(sps[0], fr, to, L), lay=lay, L=L, **k)
def on(L, rd):
    """the bus goes on as line L with passengers and leaves without a time of its own"""
    st, mi = rd; return dict(fr=st[0], to=st[-1], stops=st, rt=mi[-1], lines=[L], untimed=True, board=True, note=f'on as {L}, no time of its own')
def e(a, b, rt, note='empty, no stops on the way'):
    """an empty run between two stops (the bus goes back to where its next trip starts)"""
    return dict(fr=C(a), to=C(b), stops=[C(a), C(b)], rt=rt, note=note, untimed=True, empty=True)
def sim(name, every, why, *legs, window=None):
    last = [CUR]
    for g in legs:                                       # an empty run keeps the number of the trip before it
        if g.get('untimed') and 'lines' not in g: g['lines'] = list(last)
        last = g.get('lines', [CUR])
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

SA, SJ, SL = 'Šumperk, autobusová stanice', 'Šumperk, Jesenická železniční stanice', 'Šumperk, Lidická krytý bazén'
JA, ZU, VI, JV = 'Jeseník, autobusové nádraží', 'Žulová, autobusová stanice', 'Vidnava, náměstí', 'Javorník, autobusová stanice'
HP, HZ, SM = 'Hanušovice, Potraviny', 'Hanušovice, železniční stanice', 'Staré Město, náměstí'

# ------------------------------------------------------------------------------------------------ Šumperk – Ruda nad Moravou – Bušín – Štíty
CUR = '202'; SK = 'Štědrákova Lhota, konečná'
line(CUR, [SA, 'Hrabenov, kaple', 'Ruda nad Moravou, železniční stanice', S(SK)],
 'Šumperk – Hrabenov – Ruda nad Moravou – Hostice – Štědrákova Lhota on the real minutes: Šumperk 15:00 and 18:40, Štědrákova Lhota 12:35, 15:50 and 19:35. The 19:40 from Šumperk is the '
 'repeat of the real 11:40. The real 15:50 ends at the Ruda railway station; here it runs on to Šumperk.',
 sim('202', 480, 'Every 480, 2 buses: Šumperk 11:40, 15:00, 18:40, 45 minutes; Štědrákova Lhota, konečná 12:35, 15:50, 19:35 back, 45 minutes.',
     real(SA, S(SK), ['11:40', '15:00', '18:40']), real(S(SK), SA, ['12:35', '15:50', '19:35'], part('12:35'))))
CUR = '206'; BH, ST, PT = 'Bušín, hřbitov', 'Štíty, náměstí', 'Písařov, točna'
line(CUR, [SA, 'Chromeč, náves', 'Olšany, závod', BH, PT, ST],
 'Šumperk – Bludov – Chromeč – Olšany – Bušín every 80 minutes, and two trips on through Písařov to Štíty at 15:05 and 18:30. Simplified: the real buses leave Šumperk at uneven minutes between '
 '13:15 and 18:30 and some turn at Chromeč or at Olšany, závod. The trips to Štíty and the 16:25 back are on the real minutes; the 12:20 from Štíty is '
 'from Písařov, škola on the real 12:35 by Jakubovice. One real 13:15 from Šumperk goes round by Vyšehoří, which has 207 and 286 (Zábřežsko page).',
 sim('206', 80, 'Every 80, 1 bus: Šumperk 12:07, 13:27, 14:47, 16:07, 17:27, 18:47 – Bohutín – Olšany – Bušín, hřbitov, 39 minutes; Bušín 12:50, 14:10, 15:30, 16:50, 18:10, 19:30 back, '
     '33 minutes.',
     go(SA, BH, '13:27', part('16:10'), core_to='Chromeč, náves', notvia=[PT]), go(BH, SA, '14:10', part('18:47'), knot='Chromeč, náves', notvia=[PT])),
 sim('206 Štíty', 480, 'Every 480, 1 bus: Šumperk 15:05 – Písařov, škola – Štíty, 68 minutes; Štíty 16:25 back, 55 minutes; Šumperk 18:30 – Písařov, točna – Štíty, 54 minutes; Štíty 12:20 – Písařov, škola – Jakubovice – '
     'Šumperk, 70 minutes.',
     real(SA, ST, ['15:05'], core_to=PT), real(ST, SA, ['16:25'], knot=PT), real(SA, ST, ['18:30'], core_to=PT), go(ST, SA, '12:20', road(part('16:25', ST, PT), part('15:05', PT, 'Písařov, škola', first=True), part('12:35')), knot='Písařov, škola')))

CUR = '219'; JK, OL = 'Janoušov, kostel', 'Alojzov, Olpa'
line(CUR, [SA, 'Hrabenov, kaple', 'Ruda nad Moravou, železniční stanice', 'Olšany, závod', BH, JK],
 'Šumperk – Hrabenov – Ruda nad Moravou – Olšany – Bušín – Jakubovice – Janoušov every two hours, and the round Janoušov – Bohdíkov, Olpa at 13:27 and back '
 'at 14:05. Simplified: the real buses leave Šumperk at 12:15, 15:05, 16:25 and 17:40, and some trips cover only Olšany – Šumperk or Bušín – Janoušov. '
 'Some real buses probably change between 219 and 206 at Olšany or Bušín (14:19, 16:49, 18:46).',
 sim('219', 120, 'Every 120, 1 bus: Šumperk :15 in even hours – Ruda – Olšany – Bušín – Jakubovice, kostel – Janoušov, 56 minutes; Janoušov :17 in odd hours back, 50 minutes.',
     go(SA, S(JK), '16:15', part('17:40'), core_to='Olšany, závod'), go(S(JK), SA, '17:17', part('17:20'), knot='Olšany, závod')),
 sim('219 Olpa', 480, 'Every 480, 1 bus: Janoušov 13:27 – Olšany – Ruda – Bohdíkov, Olpa, 31 minutes; Olpa 14:05 back by Jakubovice, kostel, 37 minutes.',
     real(S(JK), S(OL), ['13:27']), real(S(OL), S(JK), ['14:05'])))

CUR = '222'
line(CUR, [SA, 'Bludov, u zámku', 'Bludov, konečná'], 'Šumperk – Bludov, konečná on the real minutes: Šumperk 14:15, 15:05, 16:05, Bludov 14:35, 15:25, 16:25.',
 sim('222', 480, 'Every 480, 1 bus: Šumperk 14:15, 15:05, 16:05, 18 minutes; Bludov, konečná 14:35, 15:25, 16:25 back, 18 minutes.',
     real(SA, 'Bludov, konečná', ['14:15', '15:05', '16:05']), real('Bludov, konečná', SA, ['14:35', '15:25', '16:25'])))

# ------------------------------------------------------------------------------------------------ Šumperk – Sudkov – Leština – Dlouhomilov
CUR = '203'; LO, DL, KS = 'Leština, obecní úřad', 'Dlouhomilov, u Langrů', 'Dolní Studénky, kostel'
line(CUR, [SA, KS, 'Postřelmov, železniční stanice', LO, 'Brníčko, pod lipami', DL],
 'Šumperk – Sudkov – Postřelmov – Lesnice every 45 minutes, in turn to Leština and by Leština and Brníčko to Dlouhomilov. Simplified: the real buses leave Šumperk at uneven minutes and some end at '
 'Postřelmov or Brníčko; only the 16:27 out and the 13:02 and 17:55 back really reach Dlouhomilov, three minutes past Brníčko. The real 14:30 from Brníčko and 17:25 from Šumperk go by Kolšov, '
 'hájenka (line 212, Zábřežsko page), the 17:25 from Brníčko on to Leština. The school bus by Třemešek is on card 203 + 232.',
 sim('203', 90, 'Every 90, 1 bus: Šumperk 12:27, 13:57, 15:27, 16:57, 18:27, 19:57 – Sudkov – Lesnice – Leština, 32 minutes; Leština 13:01, 14:31, 16:01, 17:31, 19:01 back, 33 minutes.',
     go(SA, LO, '12:27', part('14:27'), core_to=KS), go(LO, SA, '13:01', part('15:00'), knot=KS)),
 sim('203 Dlouhomilov', 90, 'Every 90, 1 bus: Šumperk 13:12, 14:42, 16:12, 17:42, 19:12 – Postřelmov, obecní úřad – Leština – Brníčko – Dlouhomilov, 48 minutes; Dlouhomilov 12:32, 14:02, '
     '15:32, 17:02, 18:32 back straight by Lesnice, 37 minutes.',
     go(SA, DL, '13:12', part('16:27'), core_to=KS), go(DL, SA, '14:02', part('13:02'), knot=KS)))
CUR = '232'
_a, _b = part('14:17', L='203'), part('14:28', L='203')
line(CUR, [SL, 'Dolní Studénky, Třemešek', SA],
 'The two school buses by Třemešek on the real minutes: line 203 from the Šumperk bus station at 14:17 to Dolní Studénky and by Třemešek back, and the loop of line 232 from Lidická at 15:50 by Třemešek and '
 'Nový Malín, Plechy back to Lidická. One bus drives both and moves empty between the bus station and Lidická.',
 sim('203 + 232', 480, 'Every 480, 1 bus: Šumperk bus station 14:17 as 203 – Dolní Studénky, kostel – Třemešek – bus station, 26 minutes; empty to Lidická, 9 minutes; Lidická, krytý bazén 15:50 as 232 '
     '– Třemešek – Plechy – Lidická, 14 minutes; empty to the bus station, 9 minutes.',
     go(SA, SA, '14:17', road(_a, _b, stand=1), L='203', core_to='Dolní Studénky, Třemešek'), dict(e(SA, SL, 9), lines=['203']),
     real(SL, SL, ['15:50'], core_to='Dolní Studénky, Třemešek'), e(SL, SA, 9)))

# ------------------------------------------------------------------------------------------------ Šumperk – Libina – Oskava, Nový Malín, Kamenná
CUR = '204'; TK, LN = 'Třemešek, konečná', 'Libina, náměstí'
line(CUR, [SA, 'Hrabišín, náves', LN, 'Oskava, hotel Rabštýn', TK],
 'Šumperk – Hrabišín – Libina – Oskava – Třemešek every 80 minutes. Simplified: the real buses leave Šumperk at 12:40, 13:50, 14:50, 16:15, 17:10 and 18:35, and two of the six turn at '
 'Libina. The 12:40 and the 14:05 back really go round by Mostkov, kaple. The short 17:42 inside Libina (u Cásků – náměstí) has no slot.',
 sim('204', 80, 'Every 80, 2 buses: Šumperk 12:10, 13:30, 14:50, 16:10, 17:30, 18:50 – Libina – Oskava – Třemešek, 53 minutes; Třemešek 12:33, 13:53, 15:13, 16:33, 17:53, 19:13 back, 55 minutes.',
     go(SA, S(TK), '14:50', part('16:15'), core_to=LN), go(S(TK), SA, '16:33', part('17:25'), knot=LN)))

CUR = '205'
line(CUR, [SA, 'Nový Malín, obchod', 'Nový Malín, č. 212', 'Mladoňov, náves', TK],
 'Šumperk – Nový Malín – Mladoňov – Mostkov – Oskava – Třemešek on the real minutes: Šumperk 14:50 and 17:35, Třemešek 12:35 and 15:55; the 19:30 is the repeat of the real 11:30. '
 'Simplified: every trip runs the whole road. The real 17:35 turns at Mladoňov and leaves it at 18:05 (here at 18:54), the real 15:55 ends in Oskava, and the short round to Nový Malín, '
 'č. 212 at 14:15 is left to the 14:50 and to line 229.',
 sim('205', 480, 'Every 480, 1 bus: Šumperk 14:50, 17:35, 19:30, 55 minutes; Třemešek 12:35, 15:55, 18:32 back, 55 minutes.',
     go(SA, S(TK), ['14:50', '17:35', '19:30'], part('11:30'), core_to='Nový Malín, č. 212'), go(S(TK), SA, ['12:35', '15:55', '18:32'], part('12:35'), knot='Nový Malín, č. 212')))

CUR = '229'; KZ, LN2 = 'Kamenná, ŽD', 'Libina, náměstí'
line(CUR, [SA, 'Nový Malín, obchod', LN2, 'Libina, Obědné', KZ],
 'Šumperk – Libina – Kamenná on two roads, all on the real minutes: straight by Hrabišín at 15:20, back at 16:05, and through Nový Malín and Mladoňov at 12:55, back at 14:38; between the two that bus '
 'makes the short school round Kamenná 14:05 – Libina – 14:20 back.',
 sim('229', 480, 'Every 480, 1 bus: Šumperk 15:20 – Hrabišín – Libina – Kamenná, 44 minutes; Kamenná 16:05 back, 42 minutes, a minute after the bus comes in, as in reality.',
     real(SA, KZ, ['15:20']), real(KZ, SA, ['16:05'], lay=1)),
 sim('229 Mladoňov', 480, 'Every 480, 1 bus: Šumperk 12:55 – Nový Malín – Mladoňov – Libina – Kamenná, 63 minutes; Kamenná 14:05 – Libina, náměstí, 12 minutes; Libina 14:20 – Kamenná, 16 '
     'minutes; Kamenná 14:38 – Mladoňov – Šumperk, 57 minutes.',
     real(SA, KZ, ['12:55']), real(KZ, LN2, ['14:05']), real(LN2, KZ, ['14:20']), real(KZ, SA, ['14:38'])))

# ------------------------------------------------------------------------------------------------ Hanušovice, Staré Město, Malá Morava
CUR = '209'; HA, SN = 'Hanušovice, rozcestí Habartice', 'Malá Morava, Sklené, konečná'
line(CUR, [SA, 'Bratrušov, konečná', HP, HA, SN],
 'Šumperk – Bratrušov – Hanušovice – Habartice every 80 minutes, and every 160 minutes a bus on to Malá Morava and Sklené. From Sklené it comes back to Hanušovice as line 227 '
 'and goes on to Šumperk as 209: nothing else ends or starts at Sklené in the afternoon, and the real buses leave as 227 two and six minutes after they came as 209. Simplified: about half of the real '
 'trips turn at Hanušovice, Potraviny, and the second real bus to Sklené leaves Šumperk at 15:10, not 16:00.',
 sim('209', 80, 'Every 80, 2 buses: Šumperk 12:40, 14:00, 15:20, 16:40, 18:00, 19:20 – Bratrušov – Hanušovice – rozcestí Habartice, 44 minutes; Habartice 12:56, 14:16, 15:36, 16:56, 18:16, 19:36 '
     'back, 45 minutes.',
     go(SA, HA, '14:00', part('14:40'), core_to=HP, notvia=[SN]), go(HA, SA, '15:36', part('15:35'), knot=HP)),
 sim('209 + 227', 160, 'Every 160, 1 bus: Šumperk 13:20, 16:00, 18:40 as 209 – Hanušovice – Podlesí – Vysoký Potok – Sklené, 83 minutes; Sklené 12:05, 14:45, 17:25 as 227 to the Hanušovice railway '
     'station, 30 minutes; from there without a time of its own as 209 – Bratrušov – Šumperk, 38 minutes.',
     go(SA, SN, '13:20', part('13:20')), go(SN, HZ, '14:45', part('14:45', L='227'), L='227'), on('209', road(part('17:02', HZ, HP, L='227'), part('17:05')))))

CUR = '227'; MP, ZT = 'Malá Morava, pošta', 'Vysoké Žibřidovice, točna'
line(CUR, [HZ, HP, 'Vlaské, dílny', 'Podlesí, radnice', MP, ZT],
 'One bus from Hanušovice, every three hours: to Malá Morava by Vojtíškov, Podlesí and Vysoký Potok and back, then to Vysoké Žibřidovice and back. The minutes 15:07, 16:10, '
 '17:02 and 17:15 are the real ones, and the turns of a minute or less are the timetable\'s own. Simplified: the real evening bus (Hanušovice, Potraviny 18:10) goes without the round through Vojtíškov '
 'and without Vysoký Potok and leaves Malá Morava at 18:40, here at 19:10. The trips from Sklené are on card 209.',
 sim('227', 180, 'Every 180, 1 bus: Hanušovice, Potraviny 12:07, 15:07, 18:07 – Vojtíškov – Podlesí – Malá Morava, pošta, 62 minutes; pošta 13:10, 16:10, 19:10 back to the railway station, 51 '
     'minutes; station 14:02, 17:02 – Vysoké Žibřidovice, točna, 13 minutes; točna 14:15, 17:15 – Potraviny, 9 minutes.',
     go(HP, MP, '15:07', part('15:07'), core_to='Podlesí, radnice'), go(MP, HZ, '16:10', part('16:10'), lay=1), go(HZ, S(ZT), '17:02', part('17:02'), lay=1), go(S(ZT), HP, '17:15', part('17:15'), lay=0)))

CUR = '213'; KU, CT = 'Kunčice, točna', 'Chrastice, točna'
line(CUR, [HP, SM, S(KU), S(CT)],
 'The bus round Staré Město on the real minutes: from Hanušovice at 12:20, the rounds through Kunčice, Nová Seninka and Stříbrnice at 13:30 and 16:35, and to Chrastice and back at 14:05. After the last '
 'round it goes on to Hanušovice for its next 12:20; really a bus runs Staré Město – Hanušovice only in the morning. Really the same bus also runs line 230 in between.',
 sim('213', 480, 'Every 480, 1 bus: Hanušovice, Potraviny 12:20 – Staré Město, 16 minutes; Staré Město, náměstí 13:30 – Kunčice – Stříbrnice – náměstí, 31 minutes; náměstí 14:05 – Chrastice, '
     'točna – náměstí, 15 minutes; náměstí 16:35 – Stříbrnice – Kunčice – náměstí – Hanušovice, 49 minutes.',
     real(HP, SM, ['12:20']), real(SM, SM, ['13:30'], core_to=S(KU)), go(SM, SM, '14:05', road(part('14:05'), part('14:12')), core_to=S(CT)),
     go(SM, HP, '16:35', road(part('16:35'), part('10:35', SM, HP, late=True)), core_to=S(KU))))
CUR = '230'; BR = 'Branná, u železniční stanice'
line(CUR, [SM, 'Vikantice, obchod', BR],
 'Staré Město – Šléglov – Vikantice – Branná on the real minutes: Staré Město 12:40, 14:35, 17:09, Branná 13:01, 15:50, 17:50. The real 12:40 and 17:09 skip Branná, náměstí and are '
 'three minutes quicker. Really one bus runs this line and 213 in turn.',
 sim('230', 480, 'Every 480, 1 bus: Staré Město, náměstí 12:40, 14:35, 17:09, 21 minutes; Branná, railway station 13:01, 15:50, 17:50 back, 22 minutes.',
     real(SM, BR, ['12:40', '14:35', '17:09'], part('14:35')), real(BR, SM, ['13:01', '15:50', '17:50'], lay=0)))

CUR = '220'; JZ, HB, BN = 'Jindřichov, železniční stanice', 'Velké Losiny, Horní Bohdíkov', 'Branná, náměstí'
line(CUR, [JZ, 'Jindřichov, Habartice, konečná', 'Pusté Žibřidovice, konečná', HB, HP, BN],
 'Round Jindřichov every two hours: railway station :45 – Habartice – station – Nové Losiny – Pusté Žibřidovice – Pekařov – Horní Bohdíkov, and back to the station. A second bus runs the other real trips '
 'on their minutes: from the station at 12:57 round by Pusté Žibřidovice and at 13:30 by Habartice to Hanušovice, from there at 14:50 to Branná and back to the station at 15:30. Simplified: the two-hourly round is the '
 'real one of 15:45, repeated. The 11:30 from Šumperk, the only bus of the day from Šumperk on that road, is left out.',
 sim('220', 120, 'Every 120, 1 bus: Jindřichov, railway station :45 in odd hours – Habartice, konečná – railway station – Nové Losiny – Pusté Žibřidovice – Horní Bohdíkov, 48 minutes; Horní Bohdíkov '
     ':35 in even hours – Jindřichov, railway station, 13 minutes.',
     go(JZ, HB, '15:45', road(part('15:45'), part('16:10'), stand=1), core_to='Jindřichov, Habartice, konečná'), go(HB, JZ, '16:35', part('16:35'))),
 sim('220 Hanušovice', 480, 'Every 480, 1 bus: Jindřichov, railway station 12:57 – Pusté Žibřidovice – railway station, 13 minutes; station 13:30 – Habartice, konečná – station – Hanušovice, Potraviny, 39 minutes; Hanušovice 14:50 – '
     'Pusté Žibřidovice – Nové Losiny – Branná, náměstí, 39 minutes; Branná 15:30 – Nové Losiny – Jindřichov, railway station, 15 minutes, a minute after the bus comes in, as in reality.',
     real(JZ, JZ, ['12:57'], core_to='Pusté Žibřidovice, konečná'), real(JZ, HP, ['13:30']), real(HP, BN, ['14:50']), real(BN, JZ, ['15:30'], lay=1)))

# ------------------------------------------------------------------------------------------------ the Desná valley
CUR = '210'; RK = 'Rejchartice, konečná'
line(CUR, [SA, 'Rapotín, kostel', RK],
 'Šumperk – Vikýřovice – Rapotín – Rejchartice every two hours. Simplified: the real buses leave Šumperk at 12:40, 15:05, 16:35 and 18:35 and turn at Rejchartice at once; the 18:35 '
 'really goes straight through Rapotín, not by Vikýřovice.',
 sim('210', 120, 'Every 120, 1 bus: Šumperk :35 in even hours, 25 minutes; Rejchartice :00 in odd hours back, 25 minutes. The bus turns in the same minute, as the real one always does.',
     go(SA, RK, '16:35', part('16:35')), go(RK, SA, '17:00', part('17:00'), lay=0)))

CUR = '214'; HK, BC = 'Hraběšice, konečná', 'Vikýřovice, BC MORAVA'
line(CUR, [SA, 'Vikýřovice, u penzionu', HK, BC],
 'Šumperk – Vikýřovice – Hraběšice on the real minutes: Šumperk 14:25, 15:20, 17:40, Hraběšice 14:45, 15:40, 18:00. The bus to BC MORAVA (14:55, back 15:02, on school days) is a line of its own, because '
 'no other bus stops there.',
 sim('214', 480, 'Every 480, 1 bus: Šumperk 14:25, 15:20, 17:40, 18 minutes; Hraběšice, konečná 14:45, 15:40, 18:00 back, 17 minutes.', real(SA, HK, ['14:25', '15:20', '17:40']), real(HK, SA, ['14:45', '15:40', '18:00'])),
 sim('214 BC MORAVA', 480, 'Every 480, 1 bus: Šumperk 14:55 – Vikýřovice, BC MORAVA, 5 minutes; back 15:02, 5 minutes.', real(SA, BC, ['14:55']), real(BC, SA, ['15:02'])))

CUR = '215'; RY, VH, PZ, PK, PV = 'Rudoltice, Rychta', 'Sedm Dvorů, hájenka', 'Petrov nad Desnou, železniční stanice', 'Petrov nad Desnou, u konečné železniční stanice', 'Petrov nad Desnou, zastávka'
line(CUR, [SA, 'Rapotín, u hřiště', PZ, PK, S(RY), S(VH)],
 'Šumperk – Petrov nad Desnou – Sobotín – Rudoltice once an hour, at the Petrov railway station at :45, and Petrov railway station – Sobotín – Vernířovice on the real minutes, mostly at :43 after the train. '
 'Simplified: the real buses leave Šumperk at 12:25, 13:30, 14:00, 14:04 and 15:30, and most to Rudoltice start at the Petrov railway station at :43. Here every bus runs the whole road; the real 14:00 turns at Rapotín, '
 'kostel (back 14:17), the 15:30 in Petrov (back 15:47) and the 18:43 from the station at the end of Petrov (back 19:04). The 13:30 runs through to Vernířovice, here a change at the station (13:45, on at 13:51). The real 19:43 goes to '
 'Rudoltice first, the real 18:24 starts one stop later at Vernířovice, kostel, and the 12:42 is the repeat of the real 20:42.',
 sim('215', 60, 'Every 60, 2 buses: Šumperk :24 – Vikýřovice – Petrov, railway station – Sobotín – Rudoltice, Rychta, 35 minutes; Rudoltice :57 back through the Petrov railway station and Rapotín, 25 minutes.',
     go(SA, S(RY), '15:24', road(part('13:30', SA, PK), part('15:43>Rychta', PK)), core_to=PV), go(S(RY), SA, '17:57', part('17:57'), knot=PK)),
 sim('215 Vernířovice', 480, 'Every 480, 1 bus: Petrov, railway station 13:51, 14:47, 15:43, 17:43, 19:43 – Sobotín – Vernířovice, Sedm Dvorů, 19 minutes; Vernířovice, Sedm Dvorů 14:12, 15:12, 16:52, 18:22 and '
     '12:42 back, 20 minutes.',
     go(PZ, S(VH), ['13:51', '14:47', '15:43', '17:43', '19:43'], part('15:43>hájenka'), core_to='Vernířovice, kostel'),
     go(S(VH), PZ, ['14:12', '15:12', '16:52', '18:22', '12:42'], part('15:12'), knot='Vernířovice, kostel')))
CUR = '218'; BU, HPR, SKV = 'Velké Losiny, Bukovice, konečná', 'Velké Losiny, hotel Praděd', 'Velké Losiny, škola'
line(CUR, [SA, 'Rapotín, u hřiště', HPR, BU, HB],
 'Šumperk – Rapotín – Velké Losiny, and from there every two hours by Maršíkov to Bukovice and every 90 minutes by the school and Žárová to Horní Bohdíkov. Simplified: the real buses to Bukovice '
 'leave Šumperk at 12:25, 14:45, 16:00 and 17:25; of the five to Horní Bohdíkov three start at Velké Losiny, hotel Praděd, and two of those (12:37 and 14:57) call at the school; here every bus out does.',
 sim('218', 120, 'Every 120, 1 bus: Šumperk :25 in even hours – Velké Losiny – Maršíkov – Bukovice, konečná, 39 minutes; Bukovice :15 in odd hours back, 30 minutes.',
     go(SA, BU, '14:25', part('14:45')), go(BU, SA, '15:15', part('15:25'))),
 sim('218 Horní Bohdíkov', 90, 'Every 90, 1 bus: Šumperk 13:09, 14:39, 16:09, 17:39, 19:09 – Velké Losiny, škola – Žárová – Horní Bohdíkov, 42 minutes; Horní Bohdíkov 12:25, 13:55, 15:25, '
     '16:55, 18:25, 19:55 back, 33 minutes.',
     go(SA, HB, '14:39', road(part('13:55', SA, HPR), part('14:57')), knot='Velké Losiny, rozcestí Ludvíkov'),
     go(HB, SA, '15:25', part('14:32'), core_to='Velké Losiny, rozcestí Ludvíkov')))

# ------------------------------------------------------------------------------------------------ Jeseník – Šumperk over Červenohorské sedlo, Jeseník town and valley
CUR = '122'
line(CUR, [SA, HPR, 'Červenohorské sedlo', 'Domašov, rozcestí', JA],
 'Šumperk – Velké Losiny – Kouty nad Desnou – Červenohorské sedlo – Jeseník on the real minutes: Šumperk 12:05, 14:05, 16:05, Jeseník 12:35, 14:15, 18:15.',
 sim('122', 480, 'Every 480, 2 buses: Šumperk 12:05, 14:05, 16:05, 80 minutes; Jeseník 12:35, 14:15, 18:15 back, 80 minutes.', real(SA, JA, ['12:05', '14:05', '16:05']), real(JA, SA, ['12:35', '14:15', '18:15'])))

CUR = '111'; BK = 'Bělá pod Pradědem, konečná'
line(CUR, [JA, 'Domašov, rozcestí', BK],
 'Jeseník – Bělá pod Pradědem once an hour at the real minutes: Jeseník :40 from 14:40 to 17:40, Bělá :03 from 13:03 to 18:03. Before that the real buses leave Jeseník at 12:00 and 13:00.',
 sim('111', 60, 'Every 60, 1 bus: Jeseník :40, 21 minutes; Bělá pod Pradědem, konečná :03 back, 22 minutes.', go(JA, BK, '14:40', part('14:40')), go(BK, JA, '14:03', part('14:03'))))

CUR = '112'; LP = 'Lázně, Priessnitz'
line(CUR, [JA, 'Jeseník, železniční stanice', S(LP)],
 'Jeseník – railway station – Lázně every 30 minutes, at :05 and :35 from both ends. Simplified: the real buses do so from 13:35 to 16:05 and run about once an hour before and after; from the bus '
 'station to the railway station three buses of 116 run besides (12:30, 14:45, 18:33), which these stand for too.',
 sim('112', 30, 'Every 30, 2 buses: Jeseník :05 and :35, 19 minutes; Lázně, Priessnitz :05 and :35 back, 18 minutes.',
     go(JA, S(LP), '13:35', part('13:35>Priessnitz'), knot='Jeseník, železniční stanice'), go(S(LP), JA, '14:35', part('14:35>nádraží'), core_to='Jeseník, železniční stanice')))
CUR = '113'; PR = 'Jeseník, průmyslová zóna'
line(CUR, [JA, PR, 'Ostružná', JZ],
 'Jeseník – Lipová-lázně – Ramzová – Ostružná – Branná – Jindřichov, one round at 13:45, back at 14:35. The loops for the shifts of the Jeseník industrial zone (13:31, 14:15, 15:15) are a '
 'line of their own; the 15:15 really runs straight to the zone, without the hospital.',
 sim('113', 480, 'Every 480, 1 bus: Jeseník 13:45 – Ostružná – Jindřichov, railway station, 45 minutes; Jindřichov 14:35 back, 41 minutes.', real(JA, JZ, ['13:45']), real(JZ, JA, ['14:35'])),
 sim('113 průmyslová zóna', 480, 'Every 480, 1 bus: Jeseník 13:31, 14:15, 15:15 – hospital – industrial zone – Jeseník, a one-way loop, 14 minutes.',
     real(JA, JA, ['13:31', '14:15'], also=['15:15'], core_to=PR)))

# ------------------------------------------------------------------------------------------------ Jeseník – Zlaté Hory
CUR = '115'; LT, VK, MZ = 'Hradec-Nová Ves, letiště', 'Velké Kunětice, škola', 'Mikulovice, železniční stanice'
line(CUR, [JA, 'Písečná, rozcestí', LT, 'Mikulovice, obecní úřad', 'Kolnovice, u Bláhů', VK],
 'Jeseník – Písečná – Hradec-Nová Ves, letiště every 90 minutes; Jeseník – Mikulovice – Kolnovice – Velké Kunětice every 160 minutes; and one round Jeseník 13:35 – Mikulovice, back at 14:00 round by '
 'letiště, on the real minutes. Simplified: Jeseník 15:00 and letiště 15:30 and 17:00 are the real minutes, and so are Jeseník 14:40 and Velké Kunětice 15:47. The real 12:57 from Kolnovice, which '
 'also goes to Jeseník by letiště, has no slot of its own.',
 sim('115', 90, 'Every 90, 1 bus: Jeseník 12:00, 13:30, 15:00, 16:30, 18:00, 19:30 – Písečná – Hradec-Nová Ves, letiště, 25 minutes; letiště 12:30, 14:00, 15:30, 17:00, 18:30 back, 25 minutes.',
     go(JA, LT, '15:00', part('15:00'), core_to='Hradec-Nová Ves, železniční stanice'), go(LT, JA, '15:30', part('15:30'))),
 sim('115 Mikulovice', 480, 'Every 480, 1 bus: Jeseník 13:35 – Mikulovice, railway station, 24 minutes; Mikulovice 14:00 – Hradec-Nová Ves, letiště – Jeseník, 52 minutes, a minute after the bus comes in, as in '
     'reality.', real(JA, MZ, ['13:35']), real(MZ, JA, ['14:00'], lay=1)),
 sim('115 Velké Kunětice', 160, 'Every 160, 1 bus: Jeseník 12:00, 14:40, 17:20 – Mikulovice – Kolnovice – Velké Kunětice, škola, 45 minutes; Velké Kunětice 13:07, 15:47, 18:27 back, 43 minutes.',
     go(JA, VK, '14:40', part('14:40'), knot='Mikulovice, Kolnovice, u Bláhů'), go(VK, JA, '15:47', part('15:47'), core_to=MZ)))
CUR = '116'; ZH, LK = 'Zlaté Hory, autobusová stanice', 'Lipová-lázně, konečná'
line(CUR, [ZH, 'Mikulovice, obecní úřad', JA, 'Lipová-lázně, obecní úřad', LK],
 'Zlaté Hory – Mikulovice – Jeseník – Lipová-lázně once an hour, all the way. The minutes are the real ones to within a few minutes: Zlaté Hory :46, Jeseník :35 both ways, Lipová :03. Simplified: '
 'really some trips start or end at Jeseník, at Lipová, obchod or at Mikulovice, and the evening ones leave Zlaté Hory at 18:15 and 19:19.',
 sim('116', 60, 'Every 60, 3 buses: Zlaté Hory :46 – Mikulovice – Jeseník – Lipová-lázně, konečná, 72 minutes; Lipová-lázně :03 – Jeseník – Zlaté Hory, 77 minutes.',
     go(ZH, LK, '14:46', road(part('14:46'), part('14:35', 'Lipová-lázně, obchod')), knot='Lipová-lázně, obecní úřad'),
     go(LK, ZH, '15:03', part('15:03'), core_to='Lipová-lázně, obecní úřad')))

CUR = '124'; DT, VM = 'Dětřichov, konečná', 'Zlaté Hory, Velamos'
line(CUR, [JA, DT, 'Rejvíz, zotavovna', 'Horní Údolí, točna', ZH, VM],
 'Jeseník – Dětřichov – Rejvíz – Horní Údolí – Zlaté Hory, on to Velamos, every 160 minutes, and three short trips to Dětřichov on the real minutes (Jeseník 14:35, 16:05, 17:35). Simplified: the real '
 'buses leave Jeseník at 12:00, 15:40 and 19:00 and the Zlaté Hory bus station at 12:15, 14:26 and 16:35, one of them from Velamos at 14:20.',
 sim('124', 160, 'Every 160, 1 bus: Jeseník 13:00, 15:40, 18:20 – Rejvíz – Horní Údolí – Zlaté Hory – Velamos, 56 minutes; Velamos 14:38, 17:18, 19:58 back, 60 minutes.',
     go(JA, VM, '15:40', road(part('12:00'), part('15:40', ZH, VM)), core_to='Rejvíz, zotavovna'), go(VM, JA, '14:38', part('14:20'), knot='Rejvíz, zotavovna')),
 sim('124 Dětřichov', 480, 'Every 480, 1 bus: Jeseník 14:35, 16:05, 17:35 – Dětřichov, konečná, 8 minutes; Dětřichov 14:45, 16:17, 17:47 back, 8 minutes.',
     real(JA, DT, ['14:35', '16:05', '17:35'], notvia=['Rejvíz, zotavovna']), real(DT, JA, ['14:45', '16:17', '17:47'], notvia=['Rejvíz, zotavovna'])))

# ------------------------------------------------------------------------------------------------ Žulová, Vidnava, Javorník
CUR = '120'; BV, VC = 'Bílá Voda, léčebna', 'Vlčice, obecní úřad'
line(CUR, [JA, ZU, VC, JV, BV],
 'Jeseník – Žulová – Vlčice – Javorník once an hour, every other bus on to Bílá Voda, on the real minutes: Jeseník :35 (to Bílá Voda 14:35 and 16:35), Bílá Voda :10, Javorník :30 to :32. One line of four rows: '
 'the bus from Bílá Voda goes out again to Javorník, and the one from Javorník to Bílá Voda. The school bus Žulová 13:30 – Javorník, 14:10 – Vlčice and 14:20 back to Javorník is a line '
 'of its own on the real minutes. Simplified: '
 'the real 12:25 and 19:00 from Jeseník leave at 12:35 and 18:35, the 14:30 from Bílá Voda at 14:10, and an extra bus Javorník 14:00 – Bílá Voda has no slot.',
 sim('120', 120, 'Every 120, 3 buses: Jeseník :35 in even hours – Žulová – Javorník – Bílá Voda, léčebna, 75 minutes; Bílá Voda :10 in even hours back to Jeseník, 75 minutes; Jeseník :35 in odd hours – '
     'Javorník, 50 minutes; Javorník :30 in odd hours back to Jeseník, 55 minutes.',
     go(JA, BV, '14:35', part('14:35'), knot='Javorník, Bílý potok'), go(BV, JA, '16:10', part('16:10'), core_to=ZU),
     go(JA, JV, '15:35', part('13:35'), core_to=VC, notvia=['Javorník, Bílý potok']), go(JV, JA, '15:30', part('15:30'), core_to=VC, notvia=['Javorník, Bílý potok'])),
 sim('120 Žulová', 480, 'Every 480, 1 bus: Žulová 13:30 – Vlčice – Javorník, 18 minutes; Javorník 14:10 – Vlčice, 10 minutes; Vlčice 14:20 – Javorník, 10 minutes, in the minute the bus comes in, as in reality; then empty to Žulová, 25 '
     'minutes.',
     real(ZU, JV, ['Žulová<13:30']), real(JV, VC, ['14:10']), real(VC, JV, ['14:20'], lay=0), e(JV, ZU, 25)))
CUR = '117'
line(CUR, [JA, ZU, 'Bernartice, obecní úřad', JV],
 'Jeseník – Žulová – Buková – Bernartice – Javorník on the real minutes: Jeseník 14:30 and 16:00, Žulová 19:30, Javorník 12:25, 14:35 and 16:20. The real 19:30 starts at Žulová; here it comes from Jeseník at '
 '19:00. The real buses from Javorník end at Žulová; here they run on to Jeseník, where the short trips from Žulová at 13:45 and 16:05 go. The 15:30 from Jeseník to Žulová has line 120 beside it.',
 sim('117', 480, 'Every 480, 2 buses: Jeseník 14:30, 16:00, 19:00 – Žulová – Bernartice – Javorník, 60 minutes; Javorník 12:25, 14:35, 16:20 back, 65 minutes.',
     go(JA, JV, ['14:30', '16:00', '19:00'], part('16:00'), knot=ZU, core_to='Bernartice, obecní úřad'), go(JV, JA, ['12:25', '14:35', '16:20'], part('5:20'), core_to='Bernartice, obecní úřad')))
CUR = '126'; VJ, SKH, KB = 'Vojtovice, rozcestí', 'Horní Skorošice, rozcestí', 'Kobylá nad Vidnavkou, škola'
line(CUR, [JA, ZU, S(KB), 'Velká Kraš, železniční stanice', VI, S(VJ)],
 'Jeseník – Žulová – Horní Skorošice – Kobylá – Velká Kraš – Vidnava every two hours, and Žulová – Horní Skorošice – Vojtovice on the real minutes. Simplified: the real 13:30 and 14:00 run from Jeseník, '
 'the 15:05 and the 16:05 from Žulová, and the buses back end at Žulová. Jeseník 14:00 and Vidnava 17:00 are real. The short train buses Velká '
 'Kraš – Vidnava are left to this line and to 119.',
 sim('126', 120, 'Every 120, 1 bus: Jeseník :00 in even hours – Žulová – Horní Skorošice – Žulová – Kobylá – Velká Kraš – Vidnava, 58 minutes; Vidnava :00 in odd hours back straight through Žulová, 55 '
     'minutes.',
     go(JA, VI, '14:00', part('14:00'), knot=S(KB)), go(VI, JA, '15:00', part('6:30>Jeseník'), core_to='Velká Kraš, železniční stanice')),
 sim('126 Vojtovice', 480, 'Every 480, 1 bus: Žulová 12:55 and 15:10 – Horní Skorošice – Petrovice – Vojtovice, 15 minutes; Vojtovice 13:15 and 15:35 back, 14 minutes.',
     real(ZU, S(VJ), ['12:55', '15:10']), real(S(VJ), ZU, ['13:15', '15:35'])))
CUR = '125'; TR, NV = 'Travná, konečná', 'Nové Vilémovice, konečná'
line(CUR, [VI, 'Horní Heřmanice, statek', JV, S(TR), S(NV)],
 'Javorník – Vlčice – Bernartice – Vidnava, Javorník – Travná and Javorník – Nové Vilémovice, all on the real minutes. The 15:00 from Vidnava takes the straight road by Bernartice to Javorník; the same bus then runs '
 'to Nové Vilémovice at 16:10, as the real one probably does. Then it goes back to Vidnava, a run the real one does not make.',
 sim('125', 480, 'Every 480, 1 bus: Javorník 12:55 – Vlčice – Buková – Bernartice – Vidnava, 45 minutes; Vidnava 14:00 back, 45 minutes.', real(JV, VI, ['12:55']), real(VI, JV, ['Vidnava<14:00'])),
 sim('125 Travná', 480, 'Every 480, 1 bus: Javorník 13:50, 15:40, 18:30 – Travná, 10 minutes; Travná 14:00, 15:53, 18:40 back, 10 minutes. The bus turns at Travná in the same minute, as the real one does.',
     real(JV, S(TR), ['13:50', '15:40', '18:30']), real(S(TR), JV, ['Travná<14:00', '15:53', '18:40'], lay=0)),
 sim('125 Nové Vilémovice', 480, 'Every 480, 1 bus: Vidnava 15:00 – Bernartice – Javorník, 27 minutes; Javorník 16:10 – Nové Vilémovice, 18 minutes; Nové Vilémovice 16:28 – Javorník – Bernartice – Vidnava, 45 '
     'minutes.', real(VI, JV, ['15:00']), real(JV, S(NV), ['16:10']), go(S(NV), VI, '16:28', road(part('16:28'), part('7:22')), lay=0, core_to=JV)))
CUR = '121'; KN = 'Velké Kunětice, škola'
line(CUR, [JA, 'Supíkovice, Národní dům', KN, 'Stará Červená Voda, obecní úřad', 'Černá Voda, pošta', ZU],
 'Jeseník – Supíkovice – Velké Kunětice – Stará Červená Voda – Černá Voda – Žulová every 80 minutes both ways; the 13:30 and the 17:30 from Jeseník and the 12:20 from Žulová are real. Simplified: in the '
 'afternoon the real buses run this road mostly one way, out to Žulová (12:15, 14:00, 14:45, 15:45, 17:30, 19:00), and the way back to Jeseník is mostly line 119 from Vidnava; here each line runs there and back. At '
 'Žulová the real buses probably go on as 118 (13:25, 15:10, 16:05). The real 14:45 goes round by Nová Červená Voda, which here has line 118.',
 sim('121', 80, 'Every 80, 2 buses: Jeseník 12:10, 13:30, 14:50, 16:10, 17:30, 18:50 – Velké Kunětice – Černá Voda – Žulová, 60 minutes; Žulová 12:20, 13:40, 15:00, 16:20, 17:40, 19:00 back, 55 minutes.',
     go(JA, ZU, '14:50', part('15:45'), core_to='Supíkovice, Národní dům'), go(ZU, JA, '15:00', part('12:20'), knot=KN)))
CUR = '118'; NC, RZ = 'Nová Červená Voda, točna', 'Stará Červená Voda, rozcestí'
line(CUR, [ZU, 'Černá Voda, pošta', S(NC), 'Stará Červená Voda, obecní úřad', VI],
 'Žulová – Černá Voda – Nová Červená Voda – Stará Červená Voda – Vidnava every two hours both ways; the 15:10 from Žulová is real. Simplified: the real buses run mostly one way, from Žulová at 13:25, 14:05, '
 '15:10, 16:05 and 19:30, and only some go round by Nová Červená Voda. Line 119 runs between Stará Červená Voda and Vidnava too.',
 sim('118', 120, 'Every 120, 1 bus: Žulová :10 in odd hours – Nová Červená Voda – Vidnava, 40 minutes; Vidnava :10 in even hours back, 42 minutes.',
     go(ZU, VI, '15:10', part('9:35'), core_to='Stará Červená Voda, obecní úřad'),
     go(VI, ZU, '14:10', road(part('12:25'), part('9:35', NC, RZ), part('10:20', RZ, ZU)), core_to='Stará Červená Voda, pošta')))
CUR = '119'; VZ = 'Velká Kraš, železniční stanice'
line(CUR, [JA, 'Supíkovice, Národní dům', KN, 'Stará Červená Voda, obecní úřad', VI, VZ],
 'Jeseník – Supíkovice – Velké Kunětice – Stará Červená Voda – Vidnava – Velká Kraš every 90 minutes both ways. The 17:20 from Velká Kraš and the 14:30 and 17:30 from Vidnava are real. Simplified: the other real buses '
 'to Jeseník leave Vidnava at 13:50, 15:30 and 16:10, from Jeseník run the 14:45 and the 16:45, and only one bus each way goes on to the Velká Kraš railway station.',
 sim('119', 90, 'Every 90, 2 buses: Jeseník 12:20, 13:50, 15:20, 16:50, 18:20, 19:50 – Velké Kunětice – Vidnava – Velká Kraš, railway station, 53 minutes; Velká Kraš 12:50, 14:20, 15:50, 17:20, 18:50 back, 54 minutes.',
     go(JA, VZ, '16:50', part('16:45'), core_to=VI), go(VZ, JA, '17:20', part('17:20'), knot=VI)))

# ------------------------------------------------------------------------------------------------ MHD Šumperk
PVT, TE = 'Šumperk, PVT', 'Šumperk, Temenice konečná'
CUR = '935231'
line(CUR, [PVT, SJ, 'Temenická křižovatka U Koruny', TE],
 'Town line 1, PVT – Jesenická, railway station – Temenice once an hour at the real minutes: Jesenická :36, Temenice :59. Simplified: every bus runs to and from PVT, really only some at '
 'school time. The extra real trips at that time, 14:10 and 15:16 out and 14:30 and 15:39 back, have no slot.',
 sim('MHD Šumperk 1', 60, 'Every 60, 1 bus: PVT :28 – Jesenická, railway station :36 – Temenice, konečná, 30 minutes; Temenice :59 back, 25 minutes, a minute after the bus comes in, as in reality.',
     go(PVT, TE, '14:28', part('14:28'), knot=SJ), go(TE, PVT, '14:59', part('12:18'), core_to=SJ, lay=1)))
CUR = '935232'
line(CUR, [SL, 'U sanatoria domov důchodců', SA, SL],
 'Town line 2, a one-way ring Lidická, krytý bazén – PVT – Jesenická, railway station – retirement home – bus station – PVT – Lidická, once an hour at the real :05 of the 15:05 and the 16:05. '
 'Simplified: the other real buses leave at 12:15, 13:00, 14:08, 16:50 and 18:10, and some skip the retirement home.',
 sim('MHD Šumperk 2', 60, 'Every 60, 1 bus: Lidická, krytý bazén :05, the ring takes 44 minutes.', go(SL, SL, '15:05', part('15:05'), core_to=SA)))
CUR = '935233'
line(CUR, [SJ, 'U sanatoria domov důchodců', 'Temenice Hasičský dům', 'Mototechna', SJ],
 'Town line 3, a one-way ring Jesenická, railway station – Lidická – retirement home – Temenice, Hasičský dům – Mototechna – Jesenická, every 40 minutes. Simplified: the real buses leave at 12:21, 13:18, '
 '13:57, 14:25, 15:00, 15:40, 16:40, 17:15, 17:49, 19:15 and 19:50; some skip the retirement home or Temenice, and the 12:21 and the 17:15 call at the hospital, which town line 4 serves from the bus station.',
 sim('MHD Šumperk 3', 40, 'Every 40, 1 bus: Jesenická, railway station 12:30, 13:10, 13:50, 14:30, 15:10, 15:50 …, the ring takes 35 minutes.', go(SJ, SJ, '15:10', part('17:49'), core_to='Zábřežská samoobsluha')))
CUR = '935234'
line(CUR, [SA, 'nemocnice', 'náměstí Republiky', SA],
 'Town line 4, a one-way ring bus station – hospital – cemetery – náměstí Republiky – bus station every 90 minutes. Simplified: the real buses leave at 13:52, 14:26, 14:58, 15:38 and 17:30.',
 sim('MHD Šumperk 4', 90, 'Every 90, 1 bus: bus station 12:58, 14:28, 15:58, 17:28, 18:58, the ring takes 32 minutes.', go(SA, SA, '14:28', part('14:26'), core_to='náměstí Republiky')))
CUR = '935235'
line(CUR, [SA, 'Šumperk, TDK'], 'Town line 5, bus station – TDK for the shifts, on the real minutes: 13:41 and 17:45, back 14:15 and 18:10.',
 sim('MHD Šumperk 5', 480, 'Every 480, 1 bus: bus station 13:41 and 17:45 – TDK, 4 minutes; TDK 14:15 and 18:10 back, 5 minutes.', real(SA, 'TDK', ['13:41', '17:45']), real('TDK', SA, ['14:15', '18:10'])))

# ------------------------------------------------------------------------------------------------ coaches
CUR = '950157'; ZV = 'Brno, ÚAN Zvonařka'
line(CUR, [JA, SA, 'Uničov, autobusová stanice', 'Olomouc, autobusové nádraží', 'Prostějov, autobusová stanice', ZV],
 'Coach Jeseník – Šumperk – Uničov – Olomouc – Brno, once a day each way: Brno 14:30 is the real one; the 13:30 from Jeseník is the repeat of the real 5:30. Four hours each way.',
 sim('950157', 480, 'Every 480, 2 coaches: Jeseník 5:30 and 13:30 – Brno, 240 minutes; Brno 14:30 back, %d minutes.' % (trip('14:30')['arr'] - trip('14:30')['dep']), real(JA, ZV, ['5:30']), real(ZV, JA, ['14:30'])))
CUR = '950901'; OS = 'Ostrava, Svinov, nádraží'
line(CUR, [JA, ZH, 'Město Albrechtice, autobusová stanice', 'Krnov, autobusová stanice', 'Opava, Těšínská', OS],
 'Coach Jeseník – Zlaté Hory – Krnov – Opava – Ostrava on the real minutes, two trips each way: Jeseník 7:45 (in the game also 15:45) and 13:05, Ostrava 13:30 and 17:20. Every trip calls at all the '
 'stops of the slow ones; really the 7:45 and the 13:30 skip some.',
 sim('950901', 480, 'Every 480, 3 coaches: Jeseník 7:45 and 13:05 – Ostrava, Svinov, 180 minutes; Ostrava, Svinov 13:30 and 17:20 back, 185 minutes.',
     real(JA, OS, ['7:45', '13:05'], part('13:05')), real(OS, JA, ['13:30', '17:20'], part('17:20'))))
CUR = '950904'; OA, PA = 'Olomouc, autobusové nádraží', 'Přerov, autobusové nádraží'
line(CUR, [JA, 'Vidly, konečná', 'Karlova Studánka, Hvězda', 'Rýmařov, autobusová stanice', 'Šternberk, autobusová stanice', OA, PA],
 'Coach Jeseník – Vidly – Karlova Studánka – Rýmařov – Šternberk – Olomouc, one of the two on to Přerov, on the real minutes: Jeseník 12:45 and 15:00, Olomouc 14:10 and 15:55. The 15:55 comes '
 'back by Vrbno, Heřmanovice and Zlaté Hory. The real 14:10 starts at Olomouc; here it comes from Přerov (13:37), as the real morning one does. In the afternoon no other bus calls at Vidly, '
 'Bílý Potok and Videlský kříž.',
 sim('950904', 480, 'Every 480, 1 coach: Jeseník 12:45 by Vidly – Rýmařov – Olomouc, 140 minutes; Olomouc 15:55 – Rýmařov – Vrbno – Heřmanovice – Zlaté Hory – Mikulovice – Jeseník, 175 minutes.',
     real(JA, OA, ['12:45']), real(OA, JA, ['15:55'])),
 sim('950904 Přerov', 480, 'Every 480, 2 coaches: Jeseník 15:00 by Vidly – Rýmařov – Olomouc – Přerov, 180 minutes; Přerov 13:37 – Olomouc – Rýmařov – Vrbno, centrum – Vidly – Jeseník, 198 minutes.',
     real(JA, PA, ['15:00']), go(PA, JA, '13:37', road(part('5:45', PA, OA), part('14:10')), knot=OA)))

c['lines'] = LINES
c['unmodelled'] = {
 '220 from Šumperk': 'The 11:30 from Šumperk by Žárová to Jindřichov, the only bus of the day from Šumperk on that road. Every 480 it would run at 19:30 too, and its bus would have to come back to Šumperk in the afternoon, when really none does. Its stops are on 218 and 220.',
 '227 from Králíky': 'The 13:55 from Králíky to Hanušovice. Line 951 serves the road from Králíky to Malá Morava (Orlickoústecko page), line 227 the rest.',
 '920': 'The buses Ostrava – Rýmařov – Šumperk are on the Opavsko · Hlučínsko page. The 920 of ARRIVA autobusy (Šumperk – Skřítek – Rýmařov) runs only at weekends.',
 'Ski bus 122': 'Jeseník – Červenohorské sedlo – Velké Losiny runs only at winter weekends.'}
c['coverage_exceptions'] = {
 'Oskava, Mostkov, kaple': 'Two trips of 204 (13:23 and 14:22). Mostkov, rozcestí Václavov, a minute away, has line 205 three times each way.',
 'Sobotín, škola': 'One round of 215 (12:51, back 13:01). Sobotín, koliba, two minutes away, has line 215 every hour.'}
c['owner_checks'] = [
 ['Two stops without a line', 'Oskava, Mostkov, kaple (204 at 13:23 and 14:22) and Sobotín, škola (215 at 12:51 and 13:01). Each has another served stop one or two minutes away.',
  'a line every 480 for each, +2 buses.'],
 ['202', 'On the real minutes. The 12:35 from Štědrákova Lhota needs a second bus.', 'the 12:35 at 13:20, 1 bus instead of 2.'],
 ['206', 'Every 80 to Bušín and two trips to Štíty. The two real 13:45 from Šumperk are 18 minutes from a slot, the 18:47 from Bušín 37. No real bus leaves Šumperk at 12:07 and 17:27 or Bušín at 18:10 '
  'and 19:30.', 'the real minutes to Bušín, every 480 with six times each way, 5 buses instead of 1.'],
 ['219', 'Every 120. The real 15:05 and 17:40 from Šumperk are 50 and 35 minutes from a slot, the short trips from Olšany at 14:20 and from Bušín at 16:50 about 40.',
  'the real minutes, every 480 with four times each way, 3 buses instead of 1.'],
 ['203', 'Every 90 on each line, so a bus every 45 minutes. The real trips from Šumperk are at most 17 minutes from a slot; back the 13:02 and the 17:55 from Dlouhomilov, the 13:30 from Brníčko and the 15:00 from Leština are 29 to 38. '
  'Every trip of the second line goes on to Dlouhomilov; really most turn at Brníčko.', 'the real minutes, every 480 with eight times each way, 4 buses instead of 2.'],
 ['204', 'Every 80 to Třemešek. The real 12:40, 13:50 and 17:10 from Šumperk are 20 to 30 minutes from a slot. The trips that really turn at Libina (13:50, 17:10, back 12:50 and 14:25) run the whole '
  'road.', 'the real minutes, every 480 with six times each way, 4 buses instead of 2.'],
 ['205', 'Every 480. The round Šumperk 14:15 – Nový Malín, č. 212 and back at 14:32 has no slot, the 18:05 from Mladoňov leaves at 18:54 and the 19:30 from Šumperk has no real bus.',
  'a second line Šumperk – Mladoňov for the 14:15 and the 17:35, +1 bus.'],
 ['209', 'Every 80 to Habartice and every 160 to Sklené. The real 14:40 and 17:10 from Šumperk are 40 and 30 minutes from a slot, the 15:10 to Sklené 50; from Sklené the 16:20 leaves at 17:25. No real '
  'bus leaves Šumperk at 16:00, 18:00 and 19:20.', 'the real minutes, every 480 with six and two times each way, 6 buses instead of 3.'],
 ['227', 'Every 180. The real 18:40 from Malá Morava leaves at 19:10. The round at 12:07 to 14:15 has no real bus.', 'the real minutes, every 480, 2 buses instead of 1.'],
 ['213, 230', 'On the real minutes, two lines. After the 16:35 round the 213 runs on from Staré Město to Hanušovice, where no real bus goes in the afternoon.',
  'one line of five rows every 160 for the one real bus, 1 bus instead of 2; then only the first round is near the real minutes.'],
 ['220', 'Every 120. Only the 15:45 round is real; the ones at 13:45, 17:45 and 19:45 have no real bus. The other real trips are on the second line, but for the 11:30 from Šumperk.',
  'only the 15:45 round, every 480, the same 1 bus; Habartice then has two buses instead of three.'],
 ['210', 'Every 120. The real 15:05 from Šumperk and the 15:30 back are 30 minutes from a slot.', 'the real minutes, every 480 with four times each way, the same 1 bus.'],
 ['215', 'Every 60 to Rudoltice, so that Petrov has 13 buses each way, really 13 and 12. From Šumperk and to Rudoltice that is 8 buses, really 5; the others stand for the real trips that run only between the station and the '
  'end of Petrov or turn on the way.', 'every 90, 1 bus instead of 2; then the 16:43 and the 19:43 from the station to Rudoltice, the 17:17 from Rudoltice and the 15:47 from Petrov to Šumperk have no bus within half an hour.'],
 ['218', 'Every 120 to Bukovice and every 90 to Horní Bohdíkov. The real 14:45, 16:00 and 17:25 from Šumperk to Bukovice are 20 to 60 minutes from a slot; to Horní Bohdíkov the 13:55 and the 18:25 are '
  'about 45.', 'the real minutes, every 480, 2 buses to Bukovice and 3 to Horní Bohdíkov instead of 1 and 1.'],
 ['111', 'Every 60. The real 12:00, 13:00 and 19:00 from Jeseník and the 19:23 from Bělá are 20 minutes from a slot.', 'the real minutes, every 480 with seven times each way, 2 buses instead of 1.'],
 ['115', 'Every 90 to letiště and every 160 to Velké Kunětice. No real bus leaves Jeseník for letiště at 12:00, 13:30 and 18:00 or for Velké Kunětice at 12:00 and 17:20. The real 12:57 from Kolnovice by '
  'letiště to Jeseník has no slot.', 'the round to Mikulovice (13:35, back 14:00) left out, 1 bus fewer; then no bus runs from Mikulovice to Hradec-Nová Ves.'],
 ['116', 'Every 60. The real 18:15 and 19:19 from Zlaté Hory are 29 and 27 minutes from a slot, the 19:23 from Lipová 20. The 14:00 leaves at 13:46 or 14:46.',
  'the real minutes, every 480 with eight times each way, 4 buses instead of 3.'],
 ['124', 'Every 160. The real 12:00 and 19:00 from Jeseník leave at 13:00 and 18:20, the 14:20 from Velamos at 14:38 and the 16:35 from Zlaté Hory at 17:24.',
  'the real minutes, every 480 with three times each way, 3 buses instead of 1.'],
 ['120', 'Every 120 in four rows. The real 19:00 from Jeseník is 25 minutes from a slot, the 14:30 from Bílá Voda 20 and the extra bus Javorník 14:00 – Bílá Voda 30.',
  'without the line from Žulová at 13:30, 1 bus fewer; Žulová – Vlčice – Javorník then has 8 buses, really 9.'],
 ['117', 'On the real minutes, 2 buses.', 'every 160, 1 bus; then the 14:30 from Jeseník is 45 minutes and the 16:20 from Javorník 75 minutes from a slot.'],
 ['126', 'Every 120. The real 13:30 from Jeseník and the 15:05 and 16:05 from Žulová are about 30 minutes from a slot, the 15:40 from Vidnava 40. At Velká Kraš this line and 119 meet the trains of 14:42, 15:41, 16:42 and '
  '18:42 within 9 minutes. The bus misses the trains of 17:41 and 19:41: the next ones to Vidnava leave at 18:50 and 20:20.',
  'a shuttle Velká Kraš – Vidnava on the real minutes (16:47, 17:47, 18:47, 19:47, back 16:30, 17:00, 18:00, 19:25), every 480, +1 bus; it meets both.'],
 ['121, 118, 119', 'Each there and back, every 80, 120 and 90. Really 121 runs six times to Žulová and once back (12:20), 118 six times towards Vidnava and twice back, 119 five times to Jeseník and twice out. '
  'Between any two villages there are as many buses as really or more, both ways, but for the 14:45 from Jeseník round by Nová Červená Voda.', 'the real minutes with empty buses back, 11 buses instead of 5.'],
 ['MHD Šumperk 1', 'Every 60. The extra trips at school time (Jesenická 14:18 and 15:16, Temenice 14:30 and 15:39) are about 20 to 30 minutes from a slot.', 'every 30, 2 buses instead of 1.'],
 ['MHD Šumperk 4', 'Every 90. The real 13:52, 14:58 and 15:38 are 20 to 36 minutes from a slot.', 'the real minutes, every 480 with five times, the same 1 bus; at 14:58 it leaves in the minute it comes in.'],
 ['950901', 'On the real minutes, 3 coaches.', 'every 240, 2 coaches; then the 7:45 from Jeseník leaves at 9:05.']]
c['network_state'] = [['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable; no diversion version is valid on 15 Dec.']]
c.pop('stand_minutes', None)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

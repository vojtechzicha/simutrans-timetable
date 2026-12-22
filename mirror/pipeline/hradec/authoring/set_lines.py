"""The line designs of the Hradec Králové page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Redesigned 22 Dec 2026 on the timetable of Tue 12 Jan 2027 by the big-city rules (each line at its own busiest two hours of the afternoon, both ends at one rate, every terminus a loop)
and the rules of 22 Dec (a card quick to type: plain intervals, one value a row where the trips allow it; buses about as many as the real line has). The reasoning is in
method-check-2026-12-22.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run. Edit and rerun scripts/run.py --audits."""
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
    hit = [s for s in pool if s.endswith(', ' + key)] or [s for s in pool if key in s]
    assert len(hit) == 1, f'{CUR} {key}: {hit}'
    return hit[0]
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    """a core point: a stop of the line, or on a joint card the exact name of a stop of the other line"""
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def path(sp, L=None): return next(t['S'] for t in T[L or CUR] if t['sp'] == sp)
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        t = next(t for t in T[CUR] if t['sp'] == sp); i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
        k.setdefault('stops', t['S'][i:j + 1]); k.setdefault('rt', t['times'][j] - t['times'][i])
    if at is not None: d['at'] = at if isinstance(at, list) or at == 'auto' else [at]
    for x in ('via', 'notvia', 'stops_via'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if at is None and 'knot_at' not in k: k['untimed'] = True
    d.update(k); return d
def leg8(L, *a, **k):
    """a leg run as another line: the bus changes number at the terminus (its trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return leg(*a, lines=[L], **k)
    finally: CUR = me
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
def sp_at(L, fr, hhmm):
    """the trip of line L that leaves stop fr at hh:mm (for stops=path(...))"""
    t0 = lib.tmin(hhmm); f = S(fr)
    hit = sorted((t['S'][0] != f, t['sp']) for t in T[L] if f in t['S'] and t['times'][t['S'].index(f)] == t0)   # a trip that starts there first
    assert len(hit) >= 1, (L, fr, hhmm); return hit[0][1]
def line(L, core, note, *sims, anchor=None):
    """City rule (rules/city-fleet-sheets.md "Which day"): the model hours are 15:00-17:00, or the line's own busiest two hours in 13:00-18:00
    when they have more than one departure more (lib.line_anchor). A sim without its own window gets those two hours; a hand anchor
    (a line whose pattern runs outside them, said on its card) sets them from anchor-30 to anchor+90, as the shared schedule step does."""
    if anchor: W = [anchor, None]
    else:
        a = lib.line_anchor(T[L], dict(peak_minute=960))
        W = [lib.hm(a['busiest'][0]), lib.hm(a['busiest'][1])] if a['moved'] else ['15:00', '17:00']
    for s in sims:
        if W[1] and 'window' not in s: s['window'] = W
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))
def on(L, other):
    """line L has no card of its own: it is on the card of another line"""
    LINES[L] = dict(core=[], note=f'On the card of {other}.', sim=[])

TH, CI, PS, NH, PZ = 'Terminál HD', 'Slezské Předměstí, Cihelna', 'Pod Strání', 'Nový Hradec Králové', 'Podzámčí'

# ------------------------------------------------------------------------------------------------ trolleybuses
CUR = '1'; KL = 'Kluky, planetárium'
line(CUR, [TH, NH, KL],
 'Trolleybus 1 Terminál HD – Fakultní nemocnice – Nový Hradec Králové every 20 minutes; the one at :34 goes on to Kluky, planetárium. The same minutes from 6:14 to 18:54. '
 'The 8:34, the 17:34 and the 18:34 end at Nový Hradec Králové; after 17:00 buses go to Kluky at 18:14, 19:21, 20:51 and 21:51, back at 17:04, 18:44, 19:51, 21:21 and 22:21.',
 sim('1', 60, 'Terminál HD :14 and :54, Nový Hradec Králové :27 and :47, 20 minutes out and 21 back, 2 trolleybuses.', leg(TH, NH, [14, 54], notvia=[KL]), leg(NH, TH, [27, 47], notvia=[KL])),
 sim('1 Kluky', 60, 'Terminál HD :34, Kluky, planetárium :04, 23 minutes out and 24 back, 1 trolleybus.', leg(TH, KL, 34), leg(KL, TH, 4)))

CUR = '2'
line(CUR, [TH, NH], 'Trolleybus 2 Terminál HD – Magistrát města – Nový Hradec Králové every 20 minutes, the same minutes from 6:04 to 19:04; only from Nový Hradec Králové they are 2 minutes later from 17:58 on.',
 sim('2', 20, '24 minutes each way, 3 trolleybuses.', leg(TH, NH, 4), leg(NH, TH, 16)))

CUR = '3'; KA, PL = 'Kukleny, Albert', 'Plačice'
line(CUR, [CI, 'Hlavní nádraží', KA, PL],
 'Trolleybus 3 from Slezské Předměstí, Cihelna through the centre and Hlavní nádraží every 15 minutes, in turn to Kukleny, Albert and to Plačice. The same minutes from 7:14 to 17:30, then about every 20. From 8:29 to 11:44 two of three go to Kukleny, Albert.',
 sim('3', 30, 'One line with Cihelna twice in its schedule: to Kukleny, Albert and back, then to Plačice and back. 28 to 32 minutes a way, 5 trolleybuses.',
     leg(CI, KA, 14, notvia=[PL]), leg(KA, CI, 24, notvia=[PL]), leg(CI, PL, 29), leg(PL, CI, 5)))

CUR = '4'
line(CUR, [TH, PS], 'Trolleybus 4 Terminál HD – Magistrát města – Na Brně – Pod Strání every 30 minutes, the same minutes from 5:30 to 20:00. One more runs from Magistrát města to Terminál HD at 15:15.',
 sim('4', 30, '21 minutes each way, 2 trolleybuses.', leg(TH, PS, 0), leg(PS, TH, 6)))

CUR = '6'
line(CUR, [TH, CI], 'Trolleybus 6 Terminál HD – Magistrát města – Slezské Předměstí, Cihelna every 20 minutes from the morning to the early afternoon. The last ones leave Terminál HD at 15:11 and Cihelna at 14:32.',
 sim('6', 20, '17 minutes out and 16 back, 2 trolleybuses.', leg(TH, CI, 11), leg(CI, TH, 12)))

CUR = '7'; MC = 'Malšovice, U Čechů'
line(CUR, [TH, MC],
 'Trolleybus 7 Terminál HD – Magistrát města – Malšovice, U Čechů every 15 minutes until 17:30, then every 20 to 30. In the afternoon two more run from Magistrát města to Terminál HD at 14:11 and 14:26. From 19:30 every second one goes round by Štefcova and Na občinách.',
 sim('7', 15, '16 minutes each way, 3 trolleybuses.', leg(TH, MC, 7, notvia=['Štefcova']), leg(MC, TH, 12, notvia=['Štefcova'])))

CUR = '21'; PU = 'Plachta, U Parku'
line(CUR, [PU, 'Magistrát města'], 'Trolleybus 21 from Plachta, U Parku through the centre and back to Plachta every 40 minutes from 9:20 to 16:40, then from 17:50 on every 40 minutes again.',
 sim('21', 40, 'One round Plachta – Zimní stadion – Magistrát města – Plachta, 27 minutes, 1 trolleybus.', leg(PU, PU, '16:00')))

CUR = '27'
line(CUR, [PS, CI],
 'Trolleybus 27 Pod Strání – Magistrát města – Slezské Předměstí, Cihelna every 20 minutes from 14:20 to 17:30, up to 2 minutes off these slots; before that every 10 to 30 minutes, later every 20 to 30. '
 'Not here: the trips from Nový Hradec Králové (after 12:00 at 12:23, 13:23 and 14:23) and to it (12:46, 13:46), and those from Alessandria to Pod Strání (13:44, 14:16).',
 sim('27', 20, '23 minutes out and 22 back, 3 trolleybuses.', leg(PS, CI, 0, notvia=[NH]), leg(CI, PS, 6, notvia=[NH])))

# ------------------------------------------------------------------------------------------------ buses
CUR = '5'; SL, DI = 'Slatina', 'Divec'
line(CUR, [TH, 'Poliklinika 2', SL, DI],
 'Bus 5 Terminál HD – Poliklinika 2 – Slatina, in turn to Slatina and on to Divec. In the afternoon the real buses leave at uneven minutes, about every 70 to each end; here every 72, so one leaves Terminál HD every 35 to 37 minutes. '
 'Really, from 12:45 to 19:45: to Slatina 12:51, 13:30, 14:45, 16:00, 17:05 and 18:18, back 12:54, 13:37, 14:01, 15:16, 16:31, 17:37 and 18:48; to Divec 13:56, 15:21, 16:31, 17:35 and 18:58, back 14:32, 15:57, 17:08, 18:14 and 19:32.',
 sim('5 Slatina', 72, '27 minutes out and 28 back, 1 bus.', leg(TH, SL, '15:58', notvia=[DI]), leg(SL, TH, '16:29', notvia=[DI])),
 sim('5 Divec', 72, '32 minutes out and 33 back, 1 bus.', leg(TH, DI, '15:21'), leg(DI, TH, '15:57')))

CUR = '8'; MS = 'Malšovice, U Střelnice'
line(CUR, [TH, MS],
 'Bus 8 Terminál HD – Fakultní nemocnice – Malšovice, U Střelnice. A daytime line, hourly from 11:23 until the last bus from Terminál HD at 13:23 and from Malšovice at 13:49; before that most go to Malšovice, U Čechů. VŠ koleje has no other bus.',
 sim('8', 60, '21 minutes each way, 1 bus.', leg(TH, MS, 23), leg(MS, TH, 49)), anchor='12:30')

CUR = '9'; LH, IP = 'Lesní hřbitov', 'Industriální park Plotiště'
line(CUR, [TH, 'Fakultní nemocnice UK', 'Na občinách', MS, LH, IP],
 'Bus 9 Terminál HD – Fakultní nemocnice – Třebeš – Na občinách every 20 minutes until 18:20, from 7:21 on two of three to Malšovice, U Střelnice and one to Lesní hřbitov. The buses stay 17 minutes at Terminál HD and then go to either end, so one line runs the three rounds in turn. '
 'From 16:01 to 17:41 every second bus goes to Lesní hřbitov. In the afternoon short trips run from Terminál HD to Industriální park Plotiště: 14:33, 15:33 and 16:27, back 14:45, 15:45 and 16:37; here once an hour. '
 'Two more afternoon buses run through Terminál HD: 12:55 from Lesní hřbitov to Industriální park, 14:15 from there to Malšovice, U Střelnice.',
 sim('9', 60, 'Terminál HD three times in its schedule: :01 to Lesní hřbitov, :21 and :41 to Malšovice, U Střelnice. 25 to 29 minutes a way, 4 buses; at these minutes a line for each end would need 5 together.',
     leg(TH, LH, 1), leg(LH, TH, 35), leg(TH, MS, 21, notvia=[LH]), leg(MS, TH, 57, notvia=[LH]), leg(TH, MS, 41, notvia=[LH]), leg(MS, TH, 17, notvia=[LH])),
 sim('9 Industriální park', 60, '7 minutes out and 9 back, 1 bus.', leg(TH, IP, 33), leg(IP, TH, 45)))

CUR = '10'; RI = 'Plotiště nad Labem, Říčařova'
line(CUR, [TH, RI, IP],
 'Bus 10 Terminál HD – Kydlinovská – Plácky – Plotiště nad Labem, Říčařova every 30 minutes from 15:19 to 17:49, one more at 14:19 and at 18:49. From 10:19 to 13:44 and from 19:49 on it goes round by Plotiště nad Labem, škola and nadjezd instead, stops that 15 has. '
 'Kotrčova has one bus each way in the afternoon, to and from Industriální park Plotiště, so that trip has its own line.',
 sim('10', 30, '14 minutes each way, 2 buses.', leg(TH, RI, 19), leg(RI, TH, 8)),
 sim('10 Industriální park', 480, 'The afternoon trip by Kotrčova: Terminál HD 14:58, back 15:21, 17 and 16 minutes, 1 bus.', leg(TH, IP, '14:58'), leg(IP, TH, '15:21')))

CUR = '11'
line(CUR, [TH, 'Parlament', 'Svinary', 'Malšovice, U Čechů'],
 'Bus 11 goes round from Terminál HD by Poliklinika 2, Parlament, Svinary and Malšovice, U Čechů back to Terminál HD, every 30 minutes from 13:24 to 16:54, later at 17:45 and hourly from 18:24 to 21:24. 17 goes the same round the other way. '
 'In the afternoon only the 13:54, 14:24 and 14:54 call at Podhůrská; here every 11 does, so the stop has a bus.',
 sim('11', 30, 'One round, 52 minutes, 2 buses.', leg(TH, TH, 24, sp=sp_at('11', TH, '14:24'))))

CUR = '12'; BH, TB, KS, HN = 'Březhrad', 'TESCO Březhrad', 'Kingspan', 'Hlavní nádraží'
line(CUR, [BH, TB, HN, 'Stoletá', CI, KS],
 'Bus 12 Březhrad – Hlavní nádraží – centre – Stoletá every 15 minutes until 17:00, towards Březhrad until 18:00. The far end changes in the afternoon: from 13:30 to 15:00 every bus from Hlavní nádraží goes to Kingspan, until 16:30 every second one, the others and all later ones to Slezské Předměstí, Cihelna. '
 'Here every second bus goes to each end. Some buses start or end at TESCO Březhrad, four stops before Březhrad; here all run to Březhrad. The way from Březhrad to Cihelna goes by WLC, as the real 15:14, 16:14, 16:48 and 18:18.',
 sim('12', 30, 'Hlavní nádraží :04 and :34 to Cihelna, :23 and :53 to Březhrad. 34 minutes out and 31 back, 3 buses.',
     leg(BH, CI, sp=sp_at('12', BH, '15:14'), knot=HN, knot_at=[4, 34], knot_rt=20, notvia=[KS]), leg(CI, BH, knot=HN, knot_at=[23, 53], core_to=TB, notvia=[KS])),
 sim('12 Kingspan', 30, 'Hlavní nádraží :19 and :49 to Kingspan, :08 and :38 to Březhrad. 35 minutes out and 34 back, 3 buses.',
     leg(BH, KS, knot=HN, knot_at=[19, 49]), leg(KS, BH, knot=HN, knot_at=[8, 38], core_to=TB, via=[KS])))

CUR = '13'; RU, RC = 'Rusek, škola', 'Rusecká'
line(CUR, [TH, RC, RU],
 'Bus 13 Terminál HD – Věkoše – Pouchov – Rusek, škola every 30 minutes from 12:05 to 18:34, every hour from 8:05 to 12:05 and in the evening. Not here: short trips to and from Rusecká, hourly from 8:35 to 12:00, then 13:40, 14:10 and 18:35.',
 sim('13', 30, '25 minutes out and 24 back, 2 buses.', leg(TH, RU, 5), leg(RU, TH, 4)))

CUR = '14'; JU = 'Jungmannova'
line(CUR, [JU, 'Magistrát města', CI],
 'Bus 14 Jungmannova – Magistrát města – Pouchov – Kingspan – Slezské Předměstí, Cihelna every 20 minutes from 13:14 to 16:00. Later a bus leaves every 20 to 45 minutes, and most of them turn at Kingspan '
 '(until 19:00 from Jungmannova 16:21, 17:06, 17:30, 17:58 and 18:56, back 17:00 and 18:28) or at Rusecká (18:26, back 18:57).',
 sim('14', 20, '30 minutes out and 29 back, 4 buses.', leg(JU, CI, 14), leg(CI, JU, 0)), anchor='14:30')

CUR = '15'; LO, PP, LE, SP = 'Lochenice', 'Předměřice nad Labem, Panelárna', 'Letiště', 'Správčice'
line(CUR, [LO, PP, TH, LE, SP],
 'Bus 15 from Lochenice or Předměřice nad Labem, Panelárna by Plotiště nad Labem and Terminál HD to Letiště, in the afternoon about three an hour each way. Some buses do not turn at Letiště but go on by Správčice to Panelárna, others go round the other way. '
 'Here two lines, each every 40 minutes: Lochenice – Letiště and back, and the whole round from Panelárna, once one way, once the other. At Terminál HD this gives the real 15:17, 15:37, 15:55, 16:11, 16:36 and 16:56 towards Letiště within 6 minutes. '
 'By Správčice there are five buses each way from 13:00 to 19:00, here nine; the others from Panelárna really turn at Letiště.',
 sim('15', 40, 'Lochenice – Terminál HD – Letiště, 38 minutes out and 35 back, 2 buses.', leg(LO, LE, '15:35', sp=sp_at('15', LO, '15:35')), leg(LE, LO, '15:35', sp=sp_at('15', LE, '15:35'))),
 sim('15 Správčice', 40, 'From Panelárna by Terminál HD, Letiště and Správčice back to Panelárna in 39 minutes, then by Správčice, Letiště and Terminál HD in 36. 2 buses.',
     leg(PP, PP, '15:55', sp=sp_at('15', PP, '15:55'), core_to=LE, via=['Gočárova třída']),
     leg(PP, PP, sp=sp_at('15', PP, '15:52'), knot=LE, knot_at=['16:01'], knot_rt=5, core_to=PP, via=['Střelnice'])))

CUR = '16'; RO, ST, SK, KZ, SZ = 'Roudnička', 'Stěžery, na růžku', 'Stěžery, Stěžírky', 'Kozlovka', 'Svobodné Dvory, škola'
line(CUR, [RO, PZ, HN, SZ, ST, KZ],
 'Bus 16 Roudnička – Podzámčí – Fakultní nemocnice – centre – Svobodné Dvory every 15 minutes, in turn to Stěžery and to Kozlovka. The real buses of 15:00 – 17:00 are up to 8 minutes off. '
 'To Stěžery every second bus goes round by Charbuzice, Stěžírky and Stěžery, CIS; back from Stěžery most go straight by Stěžery, zastávka, in the afternoon only the 14:10 and the 16:54 by Stěžírky, here one every two hours. So there are three lines to Stěžery. '
 'In the afternoon some Kozlovka buses start (13:32, 16:27) or end (15:46, 16:12, 17:16, 17:50) at Podzámčí, after 17:00 some Stěžery buses too (17:20, back 18:04). Not here: afternoon short trips from Hlavní nádraží to Podzámčí and Roudnička (14:04, 14:45, 15:05, 18:33), to Hlavní nádraží (from Podzámčí 14:24 and 18:43, from Roudnička 17:23) and from Muzeum to Kozlovka (15:02).',
 sim('16', 60, 'Both ways by Stěžery, zastávka: 39 minutes out and 40 back, 2 buses.', leg(RO, ST, 5, notvia=[SK]), leg(ST, RO, 20, notvia=[SK]), window=['15:00', '17:00']),
 sim('16 Stěžírky', 120, 'Both ways by Charbuzice and Stěžírky: 42 minutes out and 43 back, 1 bus.', leg(RO, ST, '15:35', via=[SK]), leg(ST, RO, '16:50', via=[SK]), window=['15:00', '17:00']),
 sim('16 Stěžírky out', 120, 'Out by Charbuzice and Stěžírky, back by Stěžery, zastávka: 42 minutes out and 40 back, 1 bus.', leg(RO, ST, '16:35', via=[SK]), leg(ST, RO, '15:50', notvia=[SK]), window=['15:00', '17:00']),
 sim('16 Kozlovka', 30, '33 minutes each way, 3 buses.', leg(RO, KZ, knot=SZ, knot_at=[21, 51]), leg(KZ, RO, 15, core_to=PZ), window=['15:00', '17:00']))

CUR = '17'
line(CUR, [TH, 'Malšovice, U Čechů', 'Svinary', 'Parlament'],
 'Bus 17 goes the round of 11 the other way: Terminál HD – Malšovice, U Čechů – Svinary – Parlament – Terminál HD, every 30 minutes from 14:44 to 16:44. Before that it leaves at 13:01, 13:40 and 14:10, later at 17:26 and hourly from 18:03 to 21:03. '
 'In the afternoon only the 13:01, 13:40 and 14:10 call at Podhůrská; here every 17 does, as every 11 the other way. '
 'The 15:44, the 18:03 and the 20:03 go round by Svinary, Škvárovka and Běleč nad Orlicí.',
 sim('17', 30, 'One round, 55 minutes, 2 buses.', leg(TH, TH, 14, sp=sp_at('17', TH, '14:10'))))

CUR = '18'; VY = 'Vysoká nad Labem'
line(CUR, [PZ, 'Magistrát města', VY],
 'Bus 18 from Podzámčí through the centre (Zimní stadion, Magistrát města, Adalbertinum) and back, every 20 minutes from 14:13 to 17:13 with one gap at 15:51. Here every second bus comes from Vysoká nad Labem and goes back there. '
 'In the afternoon the ends really change: 14:13 and 15:37 from Podzámčí go on to Vysoká after the round, 14:23 and 16:25 from Vysoká end at Podzámčí. From 12:30 to 14:00 buses leave Vysoká at 12:39 and 13:31 and Podzámčí at 13:15 and 14:00, later every 20 to 45 minutes. '
 'Not here: 13:12 and 13:41 from Magistrát města to Podzámčí.',
 sim('18', 40, 'One round from Podzámčí, 30 minutes, 1 bus.', leg(PZ, PZ, '14:11', notvia=[VY])),
 sim('18 Vysoká', 40, 'Vysoká – Podzámčí – the round – Podzámčí – Vysoká, 46 minutes, 2 buses.', leg(VY, VY, '14:23', core_to=PZ, sp=sp_at('18', VY, '15:03'))))

CUR = '19'
line(CUR, [TH, 'FN Pohotovost - Emergency'],
 'Bus 19 from Terminál HD by Zimní stadion round the grounds of the Fakultní nemocnice and back, every 30 minutes until 14:58; the 14:28 and the 14:58 end at Magistrát města on the way back. The last bus goes from the hospital to Slezské Předměstí, Cihelna at 15:45.',
 sim('19', 30, 'One round, 38 minutes, 2 buses.', leg(TH, TH, 28, core_to='Magistrát města')), anchor='13:30')

CUR = '23'
line(CUR, [PS, 'Fakultní nemocnice UK', CI],
 'Bus 23 Pod Strání – Třebeš – Fakultní nemocnice UK – Magistrát města – Slezské Předměstí, Cihelna every 20 minutes until about 17:00, then every 30. The 15:56 from Cihelna starts at Kingspan (15:53).',
 sim('23', 20, '23 minutes out and 21 back, 3 buses.', leg(PS, CI, 8), leg(CI, PS, 16)))

CUR = '24'
line(CUR, [TH, 'Fakultní nemocnice UK', PS],
 'Bus 24 Terminál HD – Fakultní nemocnice – Třebeš – Pod Strání every 20 minutes until 17:30, the evening every 30. Three more buses: from Terminál HD 15:17, from Pod Strání 14:39 and 15:45.',
 sim('24', 20, '19 minutes out and 21 back, 3 buses.', leg(TH, PS, 9), leg(PS, TH, 14)))

CUR = '25'; TR = 'Truhlářská'
line(CUR, [PZ, 'Alessandria', TR, LE],
 'Bus 25 Podzámčí – Tesla – Alessandria – Věkoše, Slávie, about every 30 minutes from 14:04 to 18:52. From 13:14 to 16:00 most buses go on to Letiště (from Podzámčí 13:14, 14:04, 14:34, 15:22 and 15:52, back 13:49, 14:40, 15:11, 16:00 and 16:27), '
 'the 15:02, those from 8:45 to 12:45 and all from 16:22 on go to Truhlářská. Here one an hour goes to each end. The 14:14 to Podzámčí starts at akademika Bedrny.',
 sim('25', 60, 'Podzámčí :22, Truhlářská :51, 25 minutes out and 26 back, 1 bus.', leg(PZ, TR, 22), leg(TR, PZ, 51)),
 sim('25 Letiště', 60, 'Podzámčí :52, Letiště :27, 31 minutes each way, 2 buses.', leg(PZ, LE, 52), leg(LE, PZ, 27)))

c['lines'] = LINES
TT = [L for L, x in lib.load('line_class.json').items() if x.get('traction') == 'T']
c['line_modes'] = {L: 'trolleybus' for L in TT}
c['line_modes_why'] = 'Traction T in the CIS JŘ city-transport export (Linky.txt): these lines run trolleybuses; every other line runs buses.'
c['unmodelled'] = {
 '20': 'Vysoká nad Labem – Podzámčí – Pod Strání, two trips a day each way (in the afternoon from Pod Strání 13:45, from Vysoká 14:03 to Podzámčí). Every stop is on 18, 23 or 27.',
 '26': 'Terminál HD – Stěžery, Stěžírky, two trips a day each way (in the afternoon 14:35, back 14:55). Every stop is on 3 or 16.',
 '51': 'Two night buses to Dům L (0:01 from Adalbertinum, 1:34 from Dopravní podnik). Every stop is on another line.',
 '52': 'Two night buses Dům L – Dopravní podnik (1:07, 3:03). Every stop is on another line.',
 '17R': 'One extra bus, Parlament – Terminál HD 14:33. Every stop is on another line.',
 '10Š': 'A school bus, one a day: 13:11 from Plotiště nad Labem, škola to Kydlinovská. Every stop is on 10 or 15.',
 **{L: f'A school bus, one a day at {w}. Every stop is on another line.' for L, w in (('5Š', '7:30'), ('11Š', '7:17'), ('12Š', '7:25'), ('15Š', '7:15'), ('16Š', '7:11'), ('23Š', '7:21'), ('25Š', '7:24'))},
 **{L: f'Extra buses, {w}. Every stop is on another line.' for L, w in (('11R', 'Terminál HD – Parlament 5:40 and 6:40'), ('18R', 'Podzámčí – Parlament 5:28 and 6:28'), ('27R', 'Pod Strání – Pouchov, Sokolovna 5:32 and 6:32'))}}
c['coverage_exceptions'] = {
 'Běleč nad Orlicí': 'Two afternoon buses of 17 (15:44 and 18:03 from Terminál HD) go round this way. The regional lines 110, 115 and 991 stop in the village.',
 'Hradec Králové, Svinary, Škvárovka': 'Two afternoon buses of 17 (15:44 and 18:03 from Terminál HD) pass it on the way to Běleč nad Orlicí. The regional lines 110, 115 and 991 stop here.'}
c['owner_checks'] = [
 ['5', 'Each end every 72 minutes, from 15:00 to 17:00 within 5 minutes of the real buses. No slot fits the 12:51 to Slatina and the 13:37 back; the 13:56, 14:32 and 17:35 of Divec are 10 to 13 minutes off.',
  'Three real round trips to each end every 240 minutes (Terminál HD 14:45, 16:00, 17:05 and 15:21, 16:31, 17:35), 3 buses.'],
 ['9', 'One line with three rounds, six rows, 4 buses. From 15:00 to 17:00 every slot is a real bus; only the 16:41 goes to Lesní hřbitov instead of Malšovice, and later the 17:21 too. The short trips to Industriální park run every hour; the real 16:27 and 16:37 are 6 and 8 minutes earlier.',
  'Two lines, each end every 40 minutes, as the real buses run from 16:00 to 18:00 (Terminál HD 16:21 and 16:01, back 16:17 and 16:35): four rows, also 4 buses. Lesní hřbitov then has 12 buses from 12:00 to 20:00, really 7. Industriální park at its three real times each way every 480 minutes, also 1 bus.'],
 ['10', 'Buses may change between 10 and 11 at Terminál HD, which would save one bus.', 'One line 10 + 11 with the same three rows, 3 buses instead of 2 + 2.'],
 ['12', 'Every second bus to Kingspan all day. The real ones all go there from 13:30 to 15:00 and none after 16:30, so at Hlavní nádraží the 16:49 really goes to Cihelna and the 15:23 towards Březhrad comes from Kingspan.',
  'One line every 15 minutes, all to Cihelna, 5 buses. Kingspan then has only 14.'],
 ['15', 'Two lines every 40 minutes, 4 buses. Towards Plotiště two slots at Terminál HD have no real bus within 5 minutes (15:38, 16:58), and the real 15:27 and 16:44 no slot. Správčice has a bus every 40 minutes each way; really five each way from 13:00 to 19:00.',
  'The real times of 15:00 – 17:00 every 120 minutes on three lines (Lochenice – Letiště, Panelárna – Letiště, the round), 6 buses.'],
 ['16', 'To each end every 30 minutes, 15 minutes apart, 4 + 3 buses. The largest gap from 15:00 to 17:00 is 8 minutes (15:23 from Kozlovka, here 15:15). At Stěžery, zastávka three buses leave towards the centre from 15:00 to 17:00, really four.',
  'One line to Stěžery with four rows every 60 minutes, 3 buses: Roudnička :05 by zastávka and :35 by Stěžírky, back :50 by Stěžírky and :20 by zastávka. Stěžery, zastávka then has only two towards the centre.'],
 ['18', 'The round every 20 minutes, in turn from Podzámčí and from Vysoká, 3 buses: right from 14:13 to 17:13. The real 13:15, 13:31, 14:00 and 16:01 have no slot, and at 15:51 no real bus runs.',
  'Each every 48 minutes, so the round every 24, 2 buses with 2 minutes at Vysoká.'],
 ['25', 'One an hour to each end, 3 buses. The 15:22 from Podzámčí really goes to Letiště, the 16:52 to Truhlářská. Back, the 15:33 from Truhlářská and the 15:11 and 16:00 from Letiště have no slot, the 15:51 and the 15:27 no real bus.',
  'All to Truhlářská every 30 minutes, 2 buses. Letiště then has only 15.']]
c['network_state'] = [
 ['in', 'Timetables valid on Tuesday 12 Jan 2027', 'Every line runs its regular timetable.'],
 ['in', 'Poliklinika 2 towards Terminál HD', 'The stop has stood at another place since 4 May 2026, until further notice; it keeps its place in the lists of 5, 17 and 25.'],
 ['out', '22, 33, 53 and 54', 'No trip on a Tuesday.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

"""The line designs of the Mladá Boleslav city sheet (DPMB town buses): config.json -> lines, unmodelled, coverage_exceptions, owner_checks,
network_state. Designed by hand with the bus schedule method v4 and the city rules (city-fleet-sheets.md), timetable of Tue 15 Dec 2026; the
reasoning is in method-check-2026-12-17.md. Helpers as on the Jihlava sheet. Stop names are found by substring among the line's own stops, so a
renamed stop stops the run. Edit and rerun scripts/run.py."""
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
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to (its last call at to)
        t = trip(sp); i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
        k.setdefault('stops', t['S'][i:j + 1]); k.setdefault('rt', t['times'][j] - t['times'][i])
    if at is not None: d['at'] = at if isinstance(at, list) else [at]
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
def e(a, b, rt, note='empty, no stops on the way'):
    """an empty run between two stops of the town (a terminus where the trips end and the stop where the next one starts)"""
    return dict(fr=a, to=b, stops=[a, b], rt=rt, note=note, untimed=True)
def sim(name, every, why, *legs, window=None):
    last = [CUR]
    for g in legs:                                       # an empty run keeps the number of the trip before it (the bus changes number at the next trip)
        if g.get('untimed') and 'lines' not in g: g['lines'] = list(last)
        last = g.get('lines', [CUR])
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    """a core point: a stop of the line, or (on a joint card) the exact name of a stop of a line it runs on as"""
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def line(L, core, note, *sims, anchor=None, listed=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}), **({'listed': listed} if listed else {}))

MB = 'Mladá Boleslav, '
AS, VK, NV, KN, K9, MS = MB + 'autobusové stanoviště', MB + 'Václava Klementa', MB + 'Na výstavišti', MB + 'Komenského náměstí', MB + '9. května u parkoviště', MB + 'Městský stadion'
HN, KNEM, RP, AR, FO, OL = MB + 'hlavní nádraží', 'Kosmonosy, nemocnice', MB + 'Radouč PARK', MB + 'Albert Radouč', MB + 'Forum', MB + 'OLYMPIA'
SL, SA, JD, HR, PC, M5, M8 = MB + 'sídliště Na Slavoji', MB + 'Sahara náměstí', 'Josefův Důl', 'Hrdlořezy, u kapličky', MB + 'ŠKODA Parts Center', MB + 'Škoda Hala M5', 'Kosmonosy, Škoda Hala M8'
MI, FOKY, TI, VP, VD, DS, JE, PO = MB + 'Michalovice', MB + 'Havlíčkova FOKY', 'Nepřevázka, TI Auto', 'Vinec, požární zbrojnice', 'Vinec, dolní část', 'Dolní Stakory', MB + 'Jemníky', MB + 'Podlázky'
L = {n: f'2651{n}' for n in ('20', '30', '31', '33', '34', '40', '41', '42', '50', '60', '61', '62', '70', '71', '72', '73', '80')}
L.update(A='265101', B='265102', C='265103', RB='265104', RA='265105', H='265112')

# ------------------------------------------------------------------------------------------------ regular lines
CUR = L['A']
line(CUR, [KNEM, MB + 'Kaufland', MB + 'náměstí Republiky', HN],
 'Every 30 minutes: Kosmonosy, nemocnice :00 :30, hlavní nádraží :15 :45, 40 minutes each way (38 from 17:45). Out by Opravny ŠKODA, Metoděje Vlacha '
 'and 9. května u parkoviště, back by náměstí Míru, Havlíčkova and TRIO. No bus leaves Kosmonosy at 12:30 and 18:30, nor hlavní nádraží at 15:15.',
 sim('A', 30, 'Kosmonosy, nemocnice – Kaufland – náměstí Republiky – hlavní nádraží, 40 minutes each way. 3 buses.',
     leg(KNEM, HN, 0, sp=23), leg(HN, KNEM, 15, sp=24)))

CUR = L['B']
line(CUR, [VK, MB + 'Kaufland', OL, AS],
 'Every hour from Václava Klementa at :15: a loop by Kaufland and náměstí Republiky to OLYMPIA and the shops at Jičínská, back the same way, ending at '
 'autobusové stanoviště at :24 (69 minutes). Before 9:15 and from 21:15 some trips leave out Bazén Štěpánka, Electro World, Albert Jičínská or WDP '
 'Breno.',
 sim('B', 60, 'Václava Klementa – OLYMPIA – Václava Klementa – autobusové stanoviště, 69 minutes; autobusové stanoviště is an All off stop and '
     'the bus goes on empty to Václava Klementa. 2 buses.', leg(VK, AS, 15, sp=23), e(AS, VK, 2)))

CUR = L['C']
line(CUR, [KN, MS, RP, MB + 'Nový hřbitov', K9],
 'Komenského náměstí at :25 every hour, a one-way loop by Městský stadion, Radouč PARK, 17. listopadu and Nový hřbitov, ending at 9. května u '
 'parkoviště 23 to 26 minutes later. In the game the bus keeps its passengers and goes on to Komenského náměstí for the next round. Off the pattern: the trips at :55 (12:55, 13:55, 14:55, 16:55, and 5:55, 6:55 in the morning).',
 sim('C', 60, 'Komenského náměstí – Radouč PARK – Nový hřbitov – 9. května u parkoviště – Komenského náměstí, a plain loop of 28 minutes: '
     'nobody has to get off at 9. května u parkoviště. 1 bus.',
     leg(KN, K9, 25, sp=27, lay=2), dict(fr=K9, to=KN, stops=[K9, KN], rt=2, note='no stops on the way, passengers stay on', untimed=True)))

CUR = L['RA']
line(CUR, [HN, MB + 'Na výstavišti', MB + 'U Pastelky', RP, AR],
 'Two buses, each once an hour: hlavní nádraží :05 to Radouč PARK, back from Radouč PARK at :45; hlavní nádraží :25 to Albert Radouč, back from Albert '
 'Radouč at :05; 17 minutes each way. Albert Radouč has no other line. From 12:25 to 14:05 and from 18:25 the second bus runs to Radouč PARK instead '
 '(hlavní nádraží 12:25, 13:25, 18:25; Radouč PARK 13:05, 14:05, 19:05).',
 sim('RA', 60, 'hlavní nádraží – Na výstavišti – Městský stadion – Radouč PARK, 17 minutes each way. 1 bus.',
     leg(HN, RP, 5, sp=48), leg(RP, HN, 45, sp=47)),
 sim('RA Albert Radouč', 60, 'hlavní nádraží – Na výstavišti – Městský stadion – Albert Radouč, 17 minutes each way. 1 bus.',
     leg(HN, AR, 25, sp=50), leg(AR, HN, 5, sp=49)))

CUR = L['RB']
line(CUR, [FO, MB + 'Kaufland', MB + 'Na výstavišti', OL],
 'Twice an hour each way: Forum :05 and :45, OLYMPIA :10 and :30, 25 minutes. At OLYMPIA the bus leaves in the minute it arrives.',
 sim('RB', 60, 'Forum – 17. listopadu – Kaufland – Na výstavišti – náměstí Republiky – OLYMPIA, 25 minutes each way. 2 buses.',
     leg(FO, OL, [5, 45], sp=43), leg(OL, FO, [10, 30], sp=44, lay=0)))

CUR = L['34']
line(CUR, [AS, MB + 'Dubce', SA],
 'Every hour from 12:30 to 18:30: autobusové stanoviště :30, Sahara náměstí :00, 24 to 25 minutes; in the morning 6:45 and 7:45. School days only (not '
 'in the holidays).',
 sim('34', 60, 'autobusové stanoviště – ŠKODA 3. vrátnice – Rozvoj – Dubce – Bezděčín – Sahara náměstí, 25 minutes; back by Pírkovo sanatorium and '
     'sídliště Na Slavoji, 24 minutes. 1 bus.', leg(AS, SA, 30, sp=11), leg(SA, AS, 0, sp=12)))

CUR = L['71']
line(CUR, [SL, VK, 'Bradlec', KNEM],
 'A one-way loop from sídliště Na Slavoji through the centre, Kosmonosy and Bradlec and back, 56 minutes (the 14:14 61). In the afternoon '
 'it leaves at 12:34, 13:36 and 14:14, every 30 minutes from 14:54 to 16:24, then hourly at 17:04, 18:04 and 19:04 (the 14:54 and 15:54 run on school '
 'days only). No interval fits them all, so the eight from 13:36 to 18:04 are typed as they run, every 360 (6 hours on, the 18:04 falls on the real 6:04 '
 'too); the 12:34 and 19:04 are off the pattern. From 20:45 it runs from Na výstavišti only.',
 sim('71', 360, 'sídliště Na Slavoji – Václava Klementa – Kosmonosy – Bradlec – Kosmonosy, nemocnice – Václava Klementa – sídliště Na Slavoji, 56 '
     'minutes; the eight afternoon loops 13:36 to 18:04, every 360. 2 buses.',
     leg(SL, SL, ['13:36', '14:14', '14:54', '15:24', '15:54', '16:24', '17:04', '18:04'], sp=31)))

CUR = L['50']
line(CUR, [RP, MS, MB + 'AKUMA', VD, VP],
 'Hourly from 12:28 to 14:28: Radouč PARK :28, Vinec, požární zbrojnice :59, 26 minutes out by 9. května u parkoviště, 24 back by Česana and '
 'Jaselská (the 12:59 by Staroměstské náměstí). Later only every two hours: Radouč PARK 15:58 (to Vinec, dolní část) and 17:58, back 16:32 (from '
 'Vinec, dolní část) and 18:29; off the pattern here.',
 sim('50', 60, 'Radouč PARK – Městský stadion – 9. května u parkoviště – AKUMA – Neuberk – Vinec, požární zbrojnice, 26 minutes; back by Česana '
     'and Jaselská Gymnázium, 24 minutes. 1 bus.', leg(RP, VP, 28, sp=15, core_to=VD), leg(VP, RP, 59, sp=16)))

CUR = L['60']
line(CUR, [MS, MB + 'Staroměstské náměstí', MB + 'Čejetice', PO, MB + 'Jaselská Gymnázium'],
 'From 15:42 a loop from Městský stadion through Čejetice, Dalovice and Podlázky and back, 37 minutes, every 45 minutes: 15:42, 16:27, 17:12, '
 'then 18:40 and 19:27. The 16:27 runs the loop the other way round (by Jaselská first, back by náměstí Míru). Before, the buses run parts of it: '
 'Městský stadion 12:47, 14:32, 15:22 to Podlázky, Podlázky 12:53, 15:02 back, and Městský stadion 13:45 round the loop to Václava Klementa; every '
 'stop is on the loop.',
 sim('60', 45, 'Městský stadion – 9. května u parkoviště – Staroměstské náměstí – Čejetice – Dalovice – Podlázky – V rokli – Jaselská Gymnázium – '
     'Městský stadion, 37 minutes. 1 bus.', leg(MS, MS, '15:42', sp=15), window=['15:30', '17:30']), anchor='16:00')

# ------------------------------------------------------------------------------------------------ lines with no regular interval: one bus each, its real afternoon
CUR = L['61']
line(CUR, [AS, MB + 'Jaselská Gymnázium', MB + 'V rokli', MI],
 'One bus, 50 to 80 minutes apart: autobusové stanoviště 12:05, 13:10, 14:15, 15:15, 16:05, 17:25, Michalovice 12:22, 13:38, 14:44, '
 '15:41, 16:31, 17:40. The 13:10 and 14:15 go round by Debř, škola and Debř, u hřbitova (23 minutes instead of 16); those stops are on 62 and the 20 + 70 lines.',
 sim('61', 480, 'autobusové stanoviště – Na výstavišti – Jaselská Gymnázium – V rokli – Podlázky – Michalovice, 14 to 16 minutes each way; the six afternoon '
     'trips each way as they run. 1 bus.',
     leg(AS, MI, ['12:05', '13:10', '14:15', '15:15', '16:05', '17:25'], sp=15), leg(MI, AS, ['12:22', '13:38', '14:44', '15:41', '16:31', '17:40'], sp=12, lay=1),
     window=['12:00', '18:00']))

CUR = L['62']
line(CUR, [AS, RP, MB + 'Debř, škola', PO, MI],
 'A one-way loop from autobusové stanoviště by Radouč PARK, Debř, Podlázky and Michalovice and back by V rokli, 41 minutes: 12:25, 13:25, 14:40, '
 '15:35, 16:45, 17:55, 19:05, 55 to 75 minutes apart. The 12:15 and 14:05 run the loop the other way round (by V rokli first), on a second bus. School '
 'days only.',
 sim('62', 480, 'autobusové stanoviště – Radouč PARK – Debř – Hrdlořezy, Přední důl – Podlázky – Michalovice – Podlázky – V rokli – autobusové '
     'stanoviště, 41 minutes; the seven afternoon loops as they run. 1 bus.',
     leg(AS, AS, ['12:25', '13:25', '14:40', '15:35', '16:45', '17:55', '19:05'], sp=6), window=['12:00', '19:30']))

CUR = L['42']; IP, CTP = MB + 'Bezděčín, Industry Park', MB + 'Bezděčín, CTP'
line(CUR, [FOKY, VK, MB + 'Bezděčín, rozcestí', TI],
 'One bus all afternoon between Havlíčkova FOKY and Nepřevázka, TI Auto, 26 to 32 minutes, by three roads: the 13:00 out and 14:10 back go round by '
 'Bezděčín, Industry Park and CTP (the shift change), the 17:09 out by CTP and Industry Park, the 18:08 back by CTP; the others straight. '
 'No interval fits them, so each trip is typed as it runs. Industry Park and CTP have no other line here (73 is left out).',
 sim('42', 480, 'Havlíčkova FOKY 13:00, 14:50, 15:55, 17:09; Nepřevázka, TI Auto 14:10, 15:26, 16:26, 18:08. 1 bus.',
     leg(FOKY, TI, '13:00', sp=7), leg(TI, FOKY, '14:10', sp=8), leg(FOKY, TI, '14:50', sp=9), leg(TI, FOKY, '15:26', sp=10),
     leg(FOKY, TI, '15:55', sp=11), leg(TI, FOKY, '16:26', sp=12), leg(FOKY, TI, '17:09', sp=15), leg(TI, FOKY, '18:08', sp=16),
     window=['13:00', '18:40']))

CUR = L['33']
line(CUR, [AS, MB + 'náměstí Republiky', MB + 'Pírkovo sanatorium', JE],
 'One bus, three afternoon trips each way: autobusové stanoviště 12:58, 13:38, 15:53 to Jemníky (by Laurinova, ŠKODA 4. vrátnice and Dukelská '
 'škola, 17 to 20 minutes; the 12:58 also calls at Bazén Štěpánka), Jemníky 13:19, 13:55, 16:12 back by náměstí Republiky (15 minutes); the 13:55 ends at Na výstavišti, one stop short. '
 'The 12:58 to 13:55 trips run on school days only. In the evening 19:28 and 19:45 straight both ways, off the pattern here. Laurinova, u nadjezdu and '
 'Jemníky have no other line.',
 sim('33', 480, 'autobusové stanoviště – Laurinova – Dukelská škola – Rozvoj – Jemníky, 17 minutes; back by Bazén Štěpánka and náměstí Republiky, '
     '15 minutes. 1 bus.',
     leg(AS, JE, ['12:58', '13:38', '15:53'], sp=13), leg(JE, AS, ['13:19', '13:55', '16:12'], sp=10, core_to=NV, lay=0), window=['12:30', '16:30']))

CUR = L['30']
line(CUR, [DS, 'Řepov', VK, MB + 'Na Radouči', MB + 'Modrá hvězda'],
 'One bus: a loop from Dolní Stakory through Plazy and Řepov to the town ring (Městský stadion, Na Radouči, 17. listopadu, Nový hřbitov) and back, '
 '67 to 72 minutes, at 12:51, 14:01 and 15:19 (the 15:19 also calls at ŠKODA Parts Center). No minute repeats, so the three are typed as they run. '
 'The other trips only run Řepov – town (Václava Klementa 12:17 and 17:06 to Řepov, Řepov 16:40 and 19:12 to Modrá hvězda, 18:12 round the ring); '
 'their stops are on the loop.',
 sim('30', 480, 'Dolní Stakory – Plazy – Řepov – Václava Klementa – Městský stadion – Na Radouči – 17. listopadu – Nový hřbitov – Václava Klementa '
     '– Řepov – Plazy – Dolní Stakory, 67 minutes; the three afternoon loops. 1 bus.',
     leg(DS, DS, ['12:51', '14:01', '15:19'], sp=19), window=['12:30', '16:40']))

# ------------------------------------------------------------------------------------------------ buses that change number
CUR = L['41']; L40 = L['40']
line(CUR, [AS, NV, MB + 'Podolec', MB + 'Dubce', SA, MB + 'Boleslavská', M8],
 'The bus of 40 runs 41 at the Škoda shift change: 40 comes in at autobusové stanoviště 12:18 and leaves as 41 at 12:20 to Sahara náměstí, on to '
 'Kosmonosy, Škoda Hala M8 at 12:46, back at 14:10, Sahara náměstí 14:56 to autobusové stanoviště 15:20, and from Václava Klementa 15:32 as 40 again '
 '(evening: 40 in 20:16, 41 out 20:20, Škoda Hala M8 22:10). 40 is a one-way loop from Václava Klementa by Kaufland, 9. května u parkoviště, Dubce, '
 'Letecké muzeum and Sahara náměstí back to autobusové stanoviště, 44 to 46 minutes. Run apart, 40 and this 41 bus would need 2 buses (1 each); '
 'as one line they need 1. A second 41 bus runs autobusové stanoviště 13:53 and 15:38 to Sahara náměstí and back 14:20 and 16:04 (school days only), '
 'by the same road: Simutrans line 41, 1 bus. Off the pattern: the 40 at 13:47 (its stops are on 40 + 41).',
 sim('40 + 41', 480, 'One bus: 41 autobusové stanoviště 12:20 – Sahara náměstí 12:46 – Škoda Hala M8, back 14:10 – Sahara náměstí 14:56 – '
     'autobusové stanoviště; then 40 from Václava Klementa 15:32, 16:24 (round to Václava Klementa), 17:12, 18:32, 19:32, and again 41 at 20:20. '
     'Each autobusové stanoviště before Václava Klementa is an All off stop: the bus goes on empty. 1 bus.',
     leg(AS, SA, '12:20', sp=7), leg(SA, M8, '12:46', sp=10, lay=1), leg(M8, SA, '14:10', sp=9), leg(SA, AS, '14:56', sp=12, lay=1), e(AS, VK, 2),
     leg8(L40, VK, AS, '15:32', sp=11), e(AS, VK, 2), leg8(L40, VK, VK, '16:24', sp=13), leg8(L40, VK, AS, '17:12', sp=15, lay=1), e(AS, VK, 2),
     leg8(L40, VK, AS, '18:32', sp=17), e(AS, VK, 2), leg8(L40, VK, AS, '19:32', sp=19), window=['12:00', '20:20']),
 sim('41', 480, 'The second 41 bus: autobusové stanoviště 13:53 and 15:38 to Sahara náměstí, 24 minutes; back 14:20 and 16:04, 24 minutes. '
     'School days only. 1 bus.',
     leg(AS, SA, ['13:53', '15:38'], sp=15), leg(SA, AS, ['14:20', '16:04'], sp=16, lay=2), window=['13:30', '16:30']))
CUR = L40
line(CUR, [VK, AS, SA], 'On the card of 40 + 41: the bus of 40 also runs 41 at the Škoda shift change.')

CUR = L['70']; L20, L72 = L['20'], L['72']
line(CUR, [KN, VK, MB + 'Havlíčkova FOKY', 'Kosmonosy, náměstí', MB + 'Nad Debří', JD, HR, MS, M5, PC],
 '70 runs from Komenského náměstí through Kosmonosy to Josefův Důl or on to Hrdlořezy; 20 from Městský stadion by Jaselská and V rokli to Josefův '
 'Důl; 72 from Hrdlořezy to ŠKODA Parts Center at the Škoda shift change. The buses change number on the way: at Hrdlořezy 70 comes in at 12:49 and '
 'leaves as 72 at 12:52, 72 comes back at 14:47 and leaves as 70 at 15:02 (evening: 20:44 in, 72 out 20:47); at Josefův Důl 70 comes in at 13:56 '
 'and 16:46 and leaves as 20 at 13:57 and 16:47, and 20 comes in at 17:20 and leaves as 70 at 17:20. 20\'s own bus runs to the Škoda halls at the '
 'shift change (Josefův Důl 12:50 to Škoda Hala M5, back 14:10). Three buses, each its own Simutrans line with its real afternoon as one circuit, '
 'every 8 hours. Run apart, the same trips would need 5 buses (20: 2, 70: 2, 72: 1). Off the pattern: '
 '70 from Komenského náměstí 19:05 and Hrdlořezy 19:42 (the Hrdlořezy bus after 18:11).',
 sim('70 + 72', 480, 'The Hrdlořezy bus: Komenského náměstí 12:15 as 70 to Hrdlořezy, 12:52 as 72 to ŠKODA Parts Center, back 14:08, from Hrdlořezy '
     '15:02 as 70, Komenského náměstí 15:40, Hrdlořezy 16:22, Komenského náměstí 17:05, Hrdlořezy 17:42; then again 12:15 + 8 hours = 20:15, as the '
     'real evening runs. The trips to Hrdlořezy pass Josefův Důl. 1 bus.',
     leg(KN, HR, '12:15', sp=11), leg8(L72, HR, PC, '12:52', sp=6), leg8(L72, PC, HR, '14:08', sp=9), leg(HR, KN, '15:02', sp=18),
     leg(KN, HR, '15:40', sp=15), leg(HR, KN, '16:22', sp=20), leg(KN, HR, '17:05', sp=19), leg(HR, KN, '17:42', sp=24), window=['12:00', '18:15']),
 sim('20 + 70', 480, 'A Josefův Důl bus: Komenského náměstí 13:30 as 70 to Josefův Důl, 13:57 as 20 to Městský stadion; Městský stadion 15:18 as 20 '
     'to Josefův Důl and back at 15:36; Městský stadion 17:02 as 20 to Josefův Důl, 17:20 as 70 to Komenského náměstí, 18:20 as 70 to Josefův Důl and '
     'back at 18:50. 1 bus.',
     leg(KN, JD, '13:30', sp=13, notvia=[HR]), leg8(L20, JD, MS, '13:57', sp=12, notvia=[M5], lay=1), leg8(L20, MS, JD, '15:18', sp=15, notvia=[M5]),
     leg8(L20, JD, MS, '15:36', sp=16, notvia=[M5], lay=0), leg8(L20, MS, JD, '17:02', sp=17, notvia=[M5]),
     leg(JD, KN, '17:20', sp=22, notvia=[HR], lay=0), leg(KN, JD, '18:20', sp=21, notvia=[HR]), leg(JD, KN, '18:50', sp=26, notvia=[HR]),
     window=['13:00', '19:20']),
 sim('20 + 70 Škoda', 480, 'The other Josefův Důl bus: Městský stadion 12:30 as 20 to Josefův Důl, 12:50 on to Škoda Hala M5, back 14:10, Josefův Důl '
     '14:57 to autobusové stanoviště (All off), empty to Komenského náměstí for 70 at 16:20 to Josefův Důl, 16:47 as 20 to Městský stadion. Then again 12:30 + 8 hours = 20:30, as the real evening shift trip runs. 1 bus.',
     leg8(L20, MS, JD, '12:30', sp=11, notvia=[M5]), leg8(L20, JD, M5, '12:50', sp=10, lay=0), leg8(L20, M5, JD, '14:10', sp=13),
     leg8(L20, JD, AS, '14:57', sp=14), e(AS, KN, 5), leg(KN, JD, '16:20', sp=17, notvia=[HR]), leg8(L20, JD, MS, '16:47', sp=18, notvia=[M5], lay=1), window=['12:15', '17:10']))
CUR = L20
line(CUR, [MS, JD, M5], 'On the card of 70: its buses change number with 70 at Josefův Důl.')
CUR = L72
line(CUR, [HR, PC], 'On the card of 70: its bus is 70\'s, which changes number at Hrdlořezy.')

c['lines'] = LINES

c['unmodelled'] = {
 L['31']: 'Shift line to the Škoda plants, two buses at each shift change (Václava Klementa 13:04 to Kosmonosy, Škoda 14. brána and 13:11 to SAS '
          'Autosystemtechnik, back 14:05 and 14:13; the same at 5:00 and 21:00). Every stop is on 40 + 41 (Škoda Hala M8, 14. brána), 70 + 72 (SAS, '
          'Plazy, průmyslová, ŠKODA Parts Center), 30 and B.',
 L['73']: 'Shift trips autobusové stanoviště 13:27 to Bezděčín, Industry Park, back 14:11 (also 5:10, 21:27, 22:10). Every stop is on 42 (Industry Park, '
          'CTP) and 40 + 41.',
 L['80']: 'School trips, two in the morning (Havlíčkova FOKY 7:16 and 7:26 to Dukelská škola), school days only.',
 L['H']: 'Only on extraliga match days of the ice-hockey club (its own timetable note): Modrá hvězda 16:45 to the zimní stadion, back 10 minutes after the '
         'match. The zimní stadion stop has no other line.'}
c['coverage_exceptions'] = {MB + 'zimní stadion': 'Served only by H, on ice-hockey match days.'}
c['owner_checks'] = [
 [L['C'], 'Typed every 60 at :25, 1 bus: all exact; the 12:55, 13:55, 14:55 and 16:55 left off.',
  'every 120 with three departures (:25 every hour, :55 in every other hour), the same 1 bus: 12:55, 14:55 and 16:55 kept, only the 13:55 left off.'],
 [L['50'], 'Typed every 60 (Radouč PARK :28, Vinec, požární zbrojnice :59), 1 bus: exact from 12:28 to 14:59; from 15:28 the slots have no bus (listed below).',
  'typed as it runs, every 480: Radouč PARK 12:28, 13:28, 14:28, 15:58 and 17:58, back 12:59, 13:59, 14:59, 16:32 and 18:29, the same 1 bus, no slot '
  'from 12:30 to 18:30 without a bus; the 15:58 and 16:32 turn at Vinec, dolní část, so they need that road of their own.'],
 [L['71'], 'Typed every 360 as its eight afternoon loops (13:36 to 18:04), 2 buses: all exact.',
  'every 72 (13:28, 14:40, 15:52, 17:04, 18:16), 1 bus: 17:04 exact and 15:52 2 minutes before the real 15:54; the 14:14, 14:54, 15:24, 16:24 and 18:04 '
  'have no slot, and 13:28, 14:40 and 18:16 have no real loop.'],
 [L['41'], 'The second 41 bus (autobusové stanoviště 13:53 and 15:38, Sahara náměstí 14:20 and 16:04, school days) is its own Simutrans line 41, 1 bus.',
  'leave these four trips off: 1 bus fewer; their stops are all on 40 + 41.'],
 ['B + 34', 'Typed as two lines (B 2 buses, 34 1 bus). B comes in at autobusové stanoviště at :24 and 34 leaves at :30 every hour '
  '12:30-18:30; the first 34 of the afternoon (12:30) has no 34 bus coming in before it, only B at 12:24. 34\'s own bus also comes in at :24.',
  'B + 34 as one circuit (Václava Klementa :15 as B, autobusové stanoviště :30 as 34, Sahara náměstí :00 back, then empty to Václava Klementa), '
  'every 60, the same 3 buses.']]
c['network_state'] = [
 ['in', 'Timetables valid from 29 June, 1 September and 5 October 2026', 'Every line runs its regular timetable on Tuesday 15 December 2026.'],
 ['out', 'H Modrá hvězda – zimní stadion', 'Runs only on ice-hockey match days.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

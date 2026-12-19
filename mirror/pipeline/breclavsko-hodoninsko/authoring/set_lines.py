"""The line designs of the Břeclavsko · Hodonínsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 and the joined-lines rule of 18 Dec 2026 (timetable of Tue 15 Dec 2026); the reasoning per
line is in method-check-2026-12-18.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.

Through buses (passengers stay on, only the number changes) come from the IDS JMK GTFS of 28 Sep 2026 (block_id, the second trip leaving
12:00-20:00), each checked against the 15 Dec trips (same trip numbers, same minutes or within 2 min, same stops): see THROUGH below.
Edit and rerun scripts/run.py."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
ALL = {s for tr in T.values() for t in tr for s in t['S']}
SWITCH = {'672 + 673 + 671', '673 + 671'}
CUR = None
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None): return next(t for t in T[L or CUR] if t['sp'] == sp)
def path(sp, L=None): return trip(sp, L)['S']
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        t = trip(sp); i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
        k.setdefault('stops', t['S'][i:j + 1]); k.setdefault('rt', t['times'][j] - t['times'][i])
    if at is not None: d['at'] = at if isinstance(at, list) or at == 'auto' else [at]
    for x in ('via', 'notvia', 'stops_via'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if at is None and 'knot_at' not in k: k['untimed'] = True
    d.update(k); return d
def leg8(L, *a, **k):
    """a leg run as another line: the bus changes number at the stop (its trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return leg(*a, lines=[L], **k)
    finally: CUR = me
def X(key):
    """a stop of any line of the sheet, by its exact name"""
    assert key in ALL, key
    return key
def empty(fr, to, rt):
    """the bus goes back without passengers (no stops on the way): the real bus's way back is not in the timetable"""
    return dict(fr=X(fr), to=X(to), stops=[X(fr), X(to)], rt=rt, note='empty, no stops on the way', untimed=True)
def sim(name, every, why, *legs, window=None):
    if ' + ' in name:
        # a joint line types its own real trips only (`only`: picked by their departure at the leg's first stop), so no trip of the
        # lines it joins is read into it and none of its trips is typed again on another Simutrans line
        for g in legs:
            if not g.get('untimed') and isinstance(g.get('at'), list) and all(isinstance(v, str) for v in g['at']): g.setdefault('only', list(g['at']))
    if ' + ' in name and name not in SWITCH: why += ' Through bus: linked in the IDS JMK vehicle blocks of 28 Sep 2026; the same trips run on 15 Dec 2026.'
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
def C(key):
    """a core point: a stop of the line, or (on a joint card) the exact name of a stop of the line it runs on as"""
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

HU, BA, MI, VP = 'Hustopeče, autobusové nádraží', 'Břeclav, autobusové nádraží', 'Mikulov, železniční stanice', 'Velké Pavlovice, autobusové nádraží'
LE, PO, VA, KL = 'Lednice, autobusové nádraží', 'Podivín, železniční stanice', 'Valtice, autobusová stanice', 'Klobouky u Brna, náměstí'
GU, HL, MIL, KO = 'Břeclav, Gumotex', 'Hlohovec, obecní úřad', 'Milovice, restaurace', 'Kobylí'
HO, KY, CE, BR = 'Hodonín, autobusové nádraží', 'Kyjov, autobusová stanice', 'Čejč, náměstí', 'Brno, ÚAN Zvonařka'
VE, ST = 'Veselí nad Moravou, železniční stanice', 'Strážnice, autobusová stanice'

# ------------------------------------------------------------------------------------------------ Hustopeče
CUR = '521'; HR, VNS, ZZ = 'Hrušovany u Brna, železniční stanice', 'Velké Němčice, škola', 'Židlochovice, železniční stanice'
line(CUR, [HR, 'Židlochovice, autobusová stanice', 'Velké Němčice, Brněnská', HU],
 'Hrušovany u Brna – Židlochovice – Velké Němčice – Hustopeče. Every half hour in the early afternoon: Hrušovany 14:35 to 16:05 at :05 / :35, Hustopeče 13:51 to 15:21 '
 'at :21 / :51. From 16:21 the buses run Hustopeče – Židlochovice, railway station, hourly. Typed the way the real buses run them (five buses): one bus runs '
 'Hustopeče 13:51 and 15:21 and Hrušovany 14:35 and 16:05; one runs Hustopeče 14:21, back from Hrušovany 15:05; one runs Hustopeče 14:51, back 15:35, then '
 'Hustopeče 17:21 to Židlochovice, back 17:55; one runs Hustopeče 18:21 to Židlochovice, back 18:55; one runs Hustopeče 12:51, back from Hrušovany at 13:35 and on '
 'at Velké Němčice as 522 to Hustopeče (521 + 522). Off the pattern: Hrušovany 12:35 (the first trip of the 13:51 bus), Židlochovice 13:55 (a 522 bus: it arrives '
 'there as 522 at 13:47), Hustopeče 16:21 to Židlochovice (no trip of its bus comes back), Židlochovice 16:55 (the 522 bus of Hustopeče 15:38, another operator), '
 'Hustopeče 19:21 (it comes back after 20:00), and the short trips to Velké Němčice (their stops are on the line).',
 sim('521', 480, 'Hustopeče – Hrušovany u Brna, railway station, 30 minutes; back 31 minutes. One bus, two round trips as it runs: Hustopeče 13:51 and 15:21, Hrušovany 14:35 and 16:05.',
     leg(HU, HR, ['13:51', '15:21'], only=['13:51', '15:21']), leg(HR, HU, ['14:35', '16:05'], only=['14:35', '16:05']), window=['13:30', '16:30']),
 sim('521 Hrušovany', 480, 'Hustopeče – Hrušovany u Brna, railway station, 30 minutes; back 31 minutes. One bus, one round trip as it runs: Hustopeče 14:21, Hrušovany 15:05 '
     '(the bus then runs the 15:41 short trip to Velké Němčice).',
     leg(HU, HR, '14:21', only=['14:21']), leg(HR, HU, '15:05', only=['15:05']), window=['14:00', '15:30']),
 sim('521 Židlochovice', 480, 'One bus as it runs: Hustopeče 14:51 to Hrušovany (30 minutes), back at 15:35 (31 minutes); Hustopeče 17:21 to Židlochovice, railway station (27 minutes), '
     'back at 17:55 (26 minutes).',
     leg(HU, HR, '14:51', only=['14:51']), leg(HR, HU, '15:35', only=['15:35']), leg(HU, ZZ, '17:21', only=['17:21']), leg(ZZ, HU, '17:55', only=['17:55']),
     window=['14:30', '18:30']),
 sim('521 Židlochovice 2', 480, 'Hustopeče – Velké Němčice – Nosislav – Židlochovice, railway station, 27 minutes; back 26 minutes. One bus: Hustopeče 18:21, back 18:55.',
     leg(HU, ZZ, '18:21', only=['18:21']), leg(ZZ, HU, '18:55', only=['18:55']), window=['18:00', '19:30']),
 sim('521 + 522', 480, 'One bus: Hustopeče 12:51 as 521 to Hrušovany (30 minutes), back at 13:35 as 521 to Velké Němčice, škola, on at 13:55 as 522 through Křepice, '
     'Nikolčice and Kurdějov to Hustopeče (14:24).',
     leg(HU, HR, '12:51'), leg(HR, VNS, '13:35', sp=25), leg8('522', VNS, HU, sp=53, note='the bus runs on as 522'), window=['12:30', '15:00']))

CUR = '522'
line(CUR, [ZZ, 'Velké Němčice, Boudky', 'Šitbořice, Nikolčická', 'Diváky, obecní úřad', HU],
 'Židlochovice, railway station – Nosislav – Velké Němčice – Křepice – Nikolčice – Šitbořice – Diváky – Kurdějov – Hustopeče, about hourly: Židlochovice :25 from 14:25 '
 '(12:10, 13:10 before), Hustopeče 13:38, 14:08, 14:38, 15:38, 16:12, 17:12, 18:27; typed as they run (Hustopeče 12:53 off the pattern). The short trips Židlochovice – Šitbořice '
 '(14:55, 15:55, back 15:34) are off the pattern; their stops are on the line. The 13:55 from Velké Němčice is the 521 bus running on (card 521).',
 sim('522', 480, 'Židlochovice, railway station – Hustopeče, 51 to 58 minutes; back through Nikolčice, Jednota and obecní úřad, 50 to 54 minutes. Seven each way as they run.',
     leg(ZZ, HU, ['12:10', '13:10', '14:25', '15:25', '16:27', '17:25', '18:25'], stops_via=['Nikolčice, obecní úřad']), leg(HU, ZZ, ['13:38', '14:08', '14:38', '15:38', '16:12', '17:12', '18:27'], stops_via=['Nikolčice, obecní úřad']), window=['12:00', '19:00']))

CUR = '531'; PZ = 'Pouzdřany, obecní úřad'
line(CUR, [HU, 'Popice', PZ],
 'Hustopeče – Popice – Pouzdřany, one bus: Hustopeče 12:50, 14:10, 16:10, 17:15, Pouzdřany 13:10, 14:30, 16:30. No short interval fits; three round trips are typed as they run. '
 'The 17:15 and the trip Šakvice – Popice and back (14:06, 14:16) are off the pattern; their stops are on this line and on 543.',
 sim('531', 480, 'Hustopeče – Pouzdřany, 18 minutes; back 19 minutes. The bus turns at Pouzdřany in 2 minutes, as in the timetable.',
     leg(HU, PZ, ['12:50', '14:10', '16:10']), leg(PZ, HU, ['13:10', '14:30', '16:30'], lay=2), window=['12:30', '17:00']))

CUR = '543'; SO = 'Šakvice, obecní úřad'
line(CUR, [SO, 'Šakvice, železniční stanice', HU],
 'Šakvice – Hustopeče, hourly: Hustopeče :50, Šakvice :51, two buses. The bus that leaves Šakvice at 14:51 runs on at Hustopeče as 542 to Velké Pavlovice (15:13) and comes '
 'back as 542 (15:30); that hour is the Simutrans line 543 + 542, so 543 has six hourly slots each way (12:50 to 18:51); the 19:43 and 19:51 only run to the Šakvice railway station. The short trips to the Šakvice railway station are off the pattern.',
 sim('543', 480, 'Šakvice – Hustopeče, 15 minutes; back 16 to 24 minutes. Every hour 12:50 to 18:51 except the hour of 543 + 542: six departures from each end, as they run.',
     leg(HU, SO, ['12:50', '14:50', '15:50', '16:50', '17:50', '18:50'], window=['14:30', '18:00']),
     leg(SO, HU, ['12:51', '13:51', '15:51', '16:51', '17:51', '18:51'], window=['15:00', '18:30'])),
 sim('543 + 542', 480, 'One bus: Hustopeče 13:50 to Šakvice as 543, 14:51 back to Hustopeče, on at 15:13 as 542 to Velké Pavlovice, 15:30 back to Hustopeče as 542. '
     'It changes number at Hustopeče and waits there 6 minutes.',
     leg(HU, SO, '13:50'), leg(SO, HU, '14:51'), leg8('542', HU, VP, '15:13', sp=46, notvia=[BA], note='the bus runs on as 542'), leg8('542', VP, HU, '15:30', sp=49, notvia=[BA]), window=['13:30', '16:00']))

CUR = '542'; VB = 'Velké Bílovice, autobusové nádraží'
line(CUR, [BA, VB, VP, HU],
 'Břeclav – Moravský Žižkov – Velké Bílovice – Velké Pavlovice – Hustopeče, hourly: Břeclav :14, Hustopeče :53, three buses. In two hours the bus runs on beyond the bus station to Gumotex: Hustopeče 12:43 (the hourly slot is 12:53) and from Gumotex 14:16, past the bus station about 14:24 (slot 14:14); '
 'Gumotex, BORS and Pohansko are on the town lines, so these are counted on the hourly slots, 10 minutes off. Off the pattern: Břeclav 14:44 and 15:44 (to Velké Pavlovice), 13:44 (to Velké Bílovice), Hustopeče 14:23. Short trips Hustopeče – Velké Pavlovice (Hustopeče 13:13 and 16:13, back '
 '13:30 and 16:30) are their own line; the 15:13 and 15:30 are the 543 bus (card 543), the 14:30 from Velké Pavlovice is off the pattern.',
 sim('542', 60, 'Břeclav – Hustopeče, 56 minutes; back 53 minutes.', leg(BA, HU, 14), leg(HU, BA, 53)),
 sim('542 Velké Pavlovice', 480, 'Hustopeče – Velké Pavlovice, 15 minutes each way, as the real 13:13 / 13:30 and 16:13 / 16:30. One bus; it turns at Velké Pavlovice in 2 minutes.',
     leg(HU, VP, ['13:13', '16:13'], notvia=[BA], skip=['15:13'], sp=26), leg(VP, HU, ['13:30', '16:30'], notvia=[BA], skip=['15:30'], lay=2, sp=27), window=['13:00', '17:00']))

CUR = '540'; DDJ = 'Dolní Dunajovice, Jednota'
line(CUR, [MI, 'Dolní Dunajovice, rozcestí', 'Dolní Věstonice', 'Strachotín', HU],
 'Mikulov – Dolní Dunajovice – Perná – Dolní Věstonice – Strachotín – Hustopeče, hourly: Hustopeče :01, Mikulov :12 (from 14:12). Off the pattern: Mikulov 12:07, 13:27 '
 'and 14:27 (peak extras), Hustopeče 14:31. Some trips go round by Dolní Dunajovice, Jednota; the line takes it towards Mikulov, as the 16:01 and the 18:01 do.',
 sim('540', 480, 'Hustopeče – Mikulov, 47 to 52 minutes; back 46 to 56 minutes. Eight each way as they run.', leg(HU, MI, ['12:01', '13:01', '14:01', '14:31', '15:01', '16:01', '17:01', '18:01'], stops_via=[DDJ]),
     leg(MI, HU, ['12:07', '13:27', '14:12', '14:27', '15:12', '16:12', '17:12', '18:12']), window=['12:00', '19:00']))

CUR = '541'; VH = 'Velké Hostěrádky, obecní úřad'
line(CUR, [HU, 'Boleradice', KL, VH],
 'Hustopeče – Horní Bojanovice – Boleradice – Klobouky u Brna – Krumvíř – Velké Hostěrádky, hourly: Hustopeče :27, Velké Hostěrádky :40. The short trips to Boleradice '
 '(13:57) and to Klobouky (14:57, 17:27, back 15:33) are off the pattern; their stops are on the line.',
 sim('541', 480, 'Hustopeče – Velké Hostěrádky, 57 minutes; back 52 minutes. Five each way as they run, 13:00-19:00 (3 buses, as the hourly row).', leg(HU, VH, ['13:27', '14:27', '15:27', '16:27', '18:27']), leg(VH, HU, ['13:40', '14:40', '15:40', '16:40', '17:40']), window=['13:00', '19:00']))

CUR = '550'; ZR = 'Zaječí, restaurace'
line(CUR, [VP, ZR, 'Rakvice, kostel', MIL, MI],
 'Velké Pavlovice – Zaječí – Rakvice – Přítluky, Nové Mlýny – Milovice (– Mikulov), hourly: Velké Pavlovice :04, Milovice :22. Through Mikulov only single trips: '
 'Velké Pavlovice 12:04 to Mikulov and back 13:08 (both on the hourly slots), Hustopeče 14:03 to Mikulov and the 14:55 back (off the pattern). The 14:25 from Mikulov '
 'runs on at Milovice as 570, then as 555 and 159 (card 570: 550 + 570 + 555 + 159); that line covers the Mikulov stops. The short trips to Rakvice (14:01, 18:04, back 14:23) '
 'are off the pattern.',
 sim('550', 60, 'Velké Pavlovice – Milovice, 32 minutes; back round Rakvice, 33 minutes.', leg(VP, MIL, 4, notvia=[MI]), leg(MIL, VP, 22)), anchor='16:00')

CUR = '551'; VPH = 'Velké Pavlovice, Hodonínská'
line(CUR, [VP, 'Bořetice', KO, 'Brumovice, železniční stanice', KL],
 'Velké Pavlovice – Němčičky – Bořetice – Vrbice – Kobylí – Brumovice – Klobouky u Brna, hourly: Velké Pavlovice :08, Klobouky :05. Through buses: Klobouky 15:35 and '
 '16:35 to Kobylí are the 109 buses from Brno (card 109: 109 + 551); Kobylí 13:48 to Velké Pavlovice and 13:58 back are a 662 bus from Kyjov (card 662: 662 + 551). '
 'The 12:30 Velké Pavlovice – Kobylí is off the pattern.',
 sim('551', 60, 'Velké Pavlovice – Klobouky u Brna, 48 minutes; back 49 minutes.', leg(VP, KL, 8), leg(KL, VP, 5)))

# ------------------------------------------------------------------------------------------------ Břeclav, Lednice, Valtice, Mikulov
CUR = '570'
line(CUR, [MI, 'Dolní Věstonice', MIL, LE, BA],
 'Mikulov – Klentnice – Perná – Horní and Dolní Věstonice – Pavlov – Milovice – Bulhary – Lednice – Břeclav, hourly: Břeclav :07 to :10, Mikulov :33, three buses. '
 'Through buses at Lednice: Břeclav 12:40 on as 555 to Hlohovec and back 13:48 as 555, on at 14:00 as 570 to Břeclav (570 + 555 Hlohovec); Gumotex 14:30 on as 555 to Valtice '
 '(570 + 555 Valtice); Milovice 14:41 to Lednice, the 550 bus from Mikulov, on as 555 and 159 (550 + 570 + 555 + 159). Off the pattern: Břeclav 14:47 (by Pavlov, R. Gajdoše) and '
 '18:10 (to Milovice), Mikulov 12:23 (to Gumotex), Lednice 11:30 and 15:00 to Břeclav, and Gumotex 14:20 to Dolní Věstonice with the 15:25 back by Pavlov and Bulhary '
 '(stops on the line).',
 sim('570', 60, 'Břeclav – Mikulov through Lednice, Nejdek, 79 minutes; back 75 minutes.', leg(BA, MI, 7, stops_via=['Lednice, Nejdek']), leg(MI, BA, 33)),
 sim('570 + 555 Hlohovec', 480, 'One bus: Břeclav 12:40 to Lednice as 570, on at 13:01 as 555 to Hlohovec, back 13:48 as 555 to Lednice and on at 14:00 as 570 to Břeclav. '
     'It changes number at Lednice and waits there 3 and 2 minutes.',
     leg(BA, LE, '12:40', sp=30), leg8('555', LE, HL, '13:01', sp=17, note='the bus runs on as 555'), leg8('555', HL, LE, '13:48', sp=18),
     leg(LE, BA, '14:00', sp=31, note='the bus runs on as 570'), window=['12:30', '14:30']),
 sim('570 + 555 Valtice', 480, 'One bus: Gumotex 14:30 to Lednice as 570, on at 15:01 as 555 through Hlohovec to Valtice (15:17). The timetable does not say how it gets back; '
     'here it goes back to Gumotex without passengers.',
     leg(GU, LE, '14:30', sp=36), leg8('555', LE, VA, '15:01', sp=21, note='the bus runs on as 555'), empty(VA, GU, 20), window=['14:00', '16:00']),
 sim('550 + 570 + 555 + 159', 480, 'One bus: Mikulov 14:25 as 550 to Milovice, on as 570 through Bulhary to Lednice (14:58), on at 15:02 as 555 to Podivín (15:11), on at 15:16 '
     'as 159 to Čejkovice (15:41), back at 15:45 as 159 to Podivín. The timetable does not say how it gets back to Mikulov; here it goes without passengers.',
     leg8('550', MI, MIL, '14:25', sp=101), leg(MIL, LE, sp=121, note='the bus runs on as 570'), leg8('555', LE, PO, '15:02', sp=102, note='the bus runs on as 555'),
     leg8('159', PO, 'Čejkovice, u kostela', '15:16', sp=17, note='the bus runs on as 159'), leg8('159', 'Čejkovice, u kostela', PO, '15:45', sp=22),
     empty(PO, MI, 35), window=['14:00', '16:30']))

CUR = '555'; UV, BD = 'Valtice, Úvaly, na konci', 'Valtice, Boří Dvůr'
line(CUR, [PO, LE, HL, VA, UV],
 'Podivín – Lednice – Hlohovec – Valtice – Úvaly, hourly: Podivín :18, Valtice bus station :12 (from Úvaly :05). Most buses run on from Valtice to Úvaly; the 17:18 and 18:18 '
 'end at the bus station and the 12:12, 13:02 and 18:12 start there: here every bus goes to Úvaly. The 15:18 goes to Boří Dvůr through the barracks (kasárna) and comes back at '
 '16:00; those two stops have no other bus, so that hour is its own line. Through buses at Lednice: on the card of 570.',
 sim('555', 480, 'Podivín – Lednice – Hlohovec – Valtice – Úvaly, na konci, 37 minutes; back 36 minutes. Six each way as they run (every hour except the Boří Dvůr hour), two buses by the pattern.',
     leg(PO, UV, ['13:18', '14:18', '16:18', '17:18', '18:18', '19:18'], core_to=VA, notvia=[BD], window=['13:00', '17:00']),
     leg(UV, PO, knot=VA, knot_at=['12:12', '13:02', '14:12', '15:12', '17:12', '18:12'], notvia=[BD], window=['12:00', '18:30'])),
 sim('555 Boří Dvůr', 480, 'Podivín 15:18 – Valtice – kasárna – Boří Dvůr, 42 minutes; back at 16:00 (41 minutes). The bus turns in the same minute, as in the timetable.',
     leg(PO, BD, '15:18'), leg(BD, PO, '16:00', lay=0), window=['15:00', '17:00']))

CUR = '571'
line(CUR, [BA, 'Břeclav, Poštorná, kostel', VA],
 'Břeclav – Poštorná – Valtice, from 14:22 one bus every hour: Břeclav :22, Valtice :51. Before that Valtice has 13:16 (the 585 bus from Mikulov running on, card 585) and '
 '14:16, and Břeclav 14:02 is an extra; they are off the pattern.',
 sim('571', 60, 'Břeclav – Valtice, 20 minutes each way. One bus.', leg(BA, VA, 22), leg(VA, BA, 51)), anchor='15:00')

CUR = '585'
line(CUR, [MI, 'Sedlec, pošta', VA],
 'Mikulov – Sedlec – Valtice. Mikulov :10 every hour, Valtice 13:11, 14:11, 15:17, 16:03, 16:50, 18:18: no repeating minute at Valtice, so the two buses are typed as they run, '
 'six round trips in eight hours. Mikulov 12:49 runs on at Valtice as 571 to Břeclav: on its own Simutrans line, 585 + 571.',
 sim('585', 480, 'Mikulov – Valtice through the town, 36 to 42 minutes; back 29 to 35 minutes. Three buses by the pattern (the Valtice minutes leave the buses waiting).',
     leg(MI, VA, ['12:10', '13:12', '14:10', '15:10', '16:10', '17:10'], stops_via=['Mikulov, G-centrum']), leg(VA, MI, ['13:11', '14:11', '15:17', '16:03', '16:50', '18:18']), window=['12:00', '18:30']),
 sim('585 + 571', 480, 'One bus: Mikulov 12:49 as 585 to Valtice (13:12), on at 13:16 as 571 to Břeclav (13:36). The timetable does not say how it gets back; here it goes '
     'back to Mikulov without passengers.',
     leg(MI, VA, '12:49', sp=18), leg8('571', VA, BA, '13:16', sp=16, note='the bus runs on as 571'), empty(BA, MI, 45), window=['12:30', '14:30']))

CUR = '574'; LS, RK = 'Ladná, škola', 'Rakvice, kostel'
line(CUR, [BA, 'Ladná, železniční stanice', LS, PO, RK],
 'Břeclav – Stará Břeclav – Ladná, about hourly: Břeclav 12:55, 14:05, then :10 from 15:10, Ladná 13:15, 14:28, then :35 from 15:35. Two buses, typed the way they '
 'run (each operator its own): one runs Břeclav 12:55, 14:05 and 15:10 (back 13:15, 14:28, 15:35); the other comes from Gumotex at 14:20 by Podivín to Rakvice, back '
 'at 15:03 to Břeclav, and then runs the hourly trips 16:10 to 18:35. Podivín, mech. stř. and Rakvice, U Šutráku have no other bus. Read every 60 the line needed one '
 'bus less but typed 13:10, 14:10 and the Ladná 13:35 and 14:35 with no bus; the records show two regular buses. Off the pattern: the Podivín – Rakvice shuttle at '
 '12:47 / 12:55, Ladná 11:35, Břeclav 20:10.',
 sim('574', 480, 'Břeclav – Ladná, škola, 17 to 21 minutes; back 20 minutes. One bus, three round trips as it runs: Břeclav 12:55, 14:05, 15:10, Ladná 13:15 (to Gumotex), 14:28, 15:35.',
     leg(BA, LS, ['12:55', '14:05', '15:10'], only=['12:55', '14:05', '15:10']), leg(LS, BA, ['13:15', '14:28', '15:35'], only=['13:15', '14:28', '15:35']), window=['12:30', '16:00']),
 sim('574 Rakvice', 480, 'One bus as it runs: Gumotex 14:20 – Břeclav – Ladná – Podivín – Rakvice (42 minutes), back at 15:03 to Břeclav (33 minutes; the bus turns at Rakvice in one '
     'minute, as in the timetable); then Břeclav – Ladná 16:10, 17:10, 18:10, back 16:35, 17:35, 18:35; then without passengers to Gumotex.',
     leg(GU, RK, '14:20'), leg(RK, BA, '15:03', lay=1), leg(BA, LS, '16:10', only=['16:10']), leg(LS, BA, '16:35', only=['16:35']),
     leg(BA, LS, '17:10', only=['17:10']), leg(LS, BA, '17:35', only=['17:35']), leg(BA, LS, '18:10', only=['18:10']), leg(LS, BA, '18:35', only=['18:35']),
     empty(BA, GU, 5), window=['14:00', '19:00']))

CUR = '573'; PR = 'Prušánky, obecní úřad'
line(CUR, [BA, 'Hrušky', 'Moravská Nová Ves, železniční stanice', PR],
 'Břeclav – Hrušky – Moravská Nová Ves – Prušánky. Prušánky 13:10, 14:20, 15:10, 17:10, Břeclav 12:21, 13:46, 14:14, 15:21, 16:21, 18:21: more buses go out than come back '
 '(at Prušánky 6 arrive and 4 leave, 12:00-19:00). Timed at the inbound rate, every two hours: Prušánky :10 in odd hours, Břeclav :21 in even hours. Off the pattern: '
 'Břeclav 13:46, 15:21, Prušánky 14:20. The 14:14 from Pohansko is the 14:21 slot (it passes the bus station then).',
 sim('573', 120, 'Břeclav – Prušánky, 30 minutes each way. One bus.', leg(BA, PR, '16:21'), leg(PR, BA, '15:10')))

CUR = '174'; HN = 'Hrušovany nad Jevišovkou, lékárna'
line(CUR, [MI, 'Novosedly', 'Drnholec', HN],
 'Mikulov – Březí – Novosedly – Drnholec – Hrušovany nad Jevišovkou, two buses about every two hours with no repeating minute: Mikulov 14:12, 15:07, 17:17, 18:07, '
 'Hrušovany 12:51, 15:08, 16:01, 18:11. Typed as they run, four round trips in eight hours (the 15:08 starts at Lidická VÚPP, two minutes after the lékárna stop). Off the pattern: the Jevišovka round 13:07 / 13:48 (its stops are on the line). '
 'Drnholec 19:45 to Nový Přerov is the bus of 530 from Vranovice running on (Brno-venkov sheet); the 530 trip is a slot of that hourly line, so the 19:45 is a line of its own, 174 19:45 (in the game the bus runs back to Drnholec empty).',
 sim('174', 480, 'Mikulov – Novosedly, Nový Přerov – Drnholec – Hrušovany nad Jevišovkou, 42 to 52 minutes; back 40 to 52 minutes. Two buses, as in the timetable.',
     leg(MI, HN, ['14:12', '15:07', '17:17', '18:07'], core_to='Drnholec'),
     leg(HN, MI, knot='Hrušovany nad Jevišovkou, Lidická VÚPP', knot_at=['12:53', '15:08', '16:03', '18:13'], knot_rt=2), window=['12:30', '18:30']),
 sim('174 19:45', 480, 'Drnholec 19:45 to Nový Přerov, 11 minutes; the real bus comes from Vranovice as 530 (Brno-venkov sheet), in the game it runs back to Drnholec empty. One bus.',
     leg('Drnholec', 'Nový Přerov', '19:45', sp=102), empty('Nový Přerov', 'Drnholec', 11), window=['19:30', '20:20']))

CUR = '556'; DBD = 'Dolní Bojanovice, dolní zastávka'
line(CUR, [HO, DBD, PR, 'Moravský Žižkov, křižovatka', 'Velké Bílovice, autobusové nádraží', PO],
 'Hodonín – Dolní Bojanovice or Lužice – Josefov – Prušánky – Moravský Žižkov – Velké Bílovice – Podivín, hourly: Hodonín :56, Podivín :15. Between Hodonín and Josefov most of '
 'these buses go by Dolní Bojanovice; some go by Lužice (16:56, 18:56, 19:56, and back 12:45, 14:45, 18:15): the line goes by Dolní Bojanovice; Lužice has 572. Off the pattern: '
 'the peak extras Hodonín 14:26 and 15:26 and Podivín 12:45 and 14:45, and the short trips Podivín – Moravský Žižkov (12:15, back 12:55).',
 sim('556', 60, 'Hodonín – Podivín, 46 minutes; back 48 minutes, both through Dolní Bojanovice and Písečný.', leg(HO, PO, 56, via=[DBD]), leg(PO, HO, 15, via=[DBD])))

# ------------------------------------------------------------------------------------------------ Brno – Klobouky – Čejč – Hodonín
CUR = '109'
line(CUR, [BR, 'Telnice', 'Borkovany', KL, CE, 'Mutěnice, škola', HO],
 'Brno – Telnice – Klobouky u Brna – Čejč – Mutěnice – Hodonín, run by two operators. Hourly Brno :14 – Hodonín :17 through. Hourly Brno :44 to Čejč and Čejč :10 '
 'back to Brno (ČSAD Hodonín). Hodonín :47 to Čejč and Čejč :51 back (BDS-BUS; not the same buses as the Brno – Čejč trips, which belong to another operator). '
 'Brno – Klobouky u Brna short trips, about every half hour in the afternoon out of Brno and fewer back. Through buses: Brno 14:34 and 15:39 to Klobouky run on as '
 '551 to Kobylí (109 + 551); Ždánice 14:15 as 655 runs on at Čejč as 109 to Hodonín and then '
 'runs Hodonín 15:47 to Čejč and back 16:51 (card 655: 655 + 109). Off the pattern: Brno 11:44, 17:44 and 18:44 to Hodonín, 12:44 '
 'and 13:44 to Čejč, Čejč 14:00, Hodonín 12:47 and 16:47 to Čejč, 13:17, 13:37 (to Mutěnice) and 13:47.',
 sim('109', 60, 'Brno – Hodonín, 90 minutes; back 91 minutes.', leg(BR, HO, 14), leg(HO, BR, 17)),
 sim('109 Čejč', 480, 'Brno – Klobouky u Brna – Čejč, 67 minutes; back 65 minutes. Four each way as they run: Brno 13:44, 14:44, 15:44, 16:44, Čejč 14:00, 15:10, 16:10, 17:10.',
     leg(BR, CE, ['13:44', '14:44', '15:44', '16:44'], notvia=[HO]), leg(CE, BR, ['14:00', '15:10', '16:10', '17:10'], notvia=[HO]), window=['13:30', '17:30']),
 sim('109 Klobouky', 480, 'Brno – Klobouky u Brna, 46 to 49 minutes, back 46 to 49 minutes. Out of Brno more buses leave than come back (at Klobouky 10 arrive and 5 leave, '
     '13:00-19:00); timed at the rate back, five each way as they run: Brno 13:59, 14:24, 15:04, 15:24, 16:04, Klobouky 13:45, 14:49, 15:16, 15:54, 16:19. '
     'The 16:34, 17:04 and 17:34 from Brno are off the pattern.',
     leg(BR, KL, ['13:59', '14:24', '15:04', '15:24', '16:04'], notvia=[CE]), leg(KL, BR, ['13:45', '14:49', '15:16', '15:54', '16:19'], notvia=[CE]), window=['13:30', '16:30']),
 sim('109 + 551', 480, 'Two buses: Brno 14:34 and 15:39 as 109 to Klobouky u Brna, on at 15:35 and 16:35 as 551 through Morkůvky and Brumovice to Kobylí. They wait at '
     'Klobouky 12 and 7 minutes. The timetable does not say how they get back; here they go back to Brno without passengers.',
     leg(BR, KL, ['14:34', '15:39'], notvia=[CE], sp=171), leg8('551', KL, KO, ['15:35', '16:35'], sp=62, note='the bus runs on as 551'), empty(KO, BR, 55), window=['14:00', '17:00']),
 anchor='16:00')

CUR = '106'; ZA = 'Žarošice'
line(CUR, [BR, 'Slavkov u Brna, autobusová stanice', ZA, KY],
 'Brno – Slavkov u Brna – Žarošice – Dražůvky – Kyjov, hourly: Brno :42, Kyjov :57. Brno has extra buses at :12 from 14:12 to 16:12 that do not come back to Brno '
 '(at Kyjov 7 arrive and 4 leave, 13:00-17:00): off the pattern. Through buses at Žarošice: Kyjov 15:11 as 660 on at 15:42 as 106 to Brno, and Brno 17:12 as 106 on at 18:00 '
 'as 660 to Kyjov, one bus (card 660: 660 + 106).',
 sim('106', 60, 'Brno – Kyjov, 80 minutes each way.', leg(BR, KY, 42), leg(KY, BR, 57)))

CUR = '642'; BU = 'Bučovice, autobusová stanice'
line(CUR, [KY, 'Bukovany', 'Ždánice', BU],
 'Kyjov – Bukovany – Lovčice – Ždánice – Bučovice. Kyjov 14:11, 15:11, 17:11 to Bučovice, Bučovice 15:17, 16:17, 18:17 back, two buses; the 14:12 from the school and 19:11 are off the pattern. '
 'Short trips Kyjov – Ždánice (Kyjov :41 13:41-15:41, Ždánice 12:36, 15:11, 17:11) are their own line; 12:41, 16:11, 18:21, 14:18 from Šroubárna, 13:06 and 13:29 are off the pattern.',
 sim('642 Ždánice', 480, 'Kyjov – Bukovany – Lovčice – Ždánice, 25 minutes; back 27 minutes: Kyjov 13:41, 14:41, 15:41, Ždánice 12:36, 15:11, 17:11.',
     leg(KY, 'Ždánice', ['13:41', '14:41', '15:41'], notvia=[BU]), leg('Ždánice', KY, ['12:36', '15:11', '17:11'], notvia=[BU]), window=['12:30', '17:30']),
 sim('642', 480, 'Kyjov – Ždánice – Bučovice, 43 minutes; back 51 minutes. Three round trips as they run.', leg(KY, BU, ['14:11', '15:11', '17:11']), leg(BU, KY, ['15:17', '16:17', '18:17']), window=['14:00', '18:30']))

CUR = '655'; NM, ZD = 'Násedlovice, mlýn', 'Ždánice'
line(CUR, [ZD, ZA, NM, CE],
 'Ždánice – Archlebov – Žarošice – Násedlovice – Karlín – Čejč. Between Ždánice and Násedlovice about every half hour: one bus an hour goes on to Čejč (past Násedlovice '
 'towards Čejč :43, from Čejč :58), the other turns at Násedlovice, mlýn (Ždánice 14:45, 15:45, 16:50, 17:50, Násedlovice 15:46 to 17:46 at :46 and 18:16). The 16:10 from Ždánice ends at Násedlovice and goes on at 16:43 to Čejč: it is the 16:43 of the Čejč line. Through buses: Ždánice 14:15 to Čejč runs on as 109 to '
 'Hodonín, and that bus then runs the 109 trips Hodonín 15:47 to Čejč and back 16:51 (655 + 109); Násedlovice 16:46 to Žarošice runs on as 660 to Kyjov (655 + 660). Off the pattern: Čejč 12:58 and 18:58, Násedlovice 15:13 to Čejč, Ždánice 13:20, '
 '18:20 and 19:20 to Násedlovice, Násedlovice 14:16, and the Žarošice and Karlín short trips.',
 sim('655', 480, 'Ždánice – Násedlovice – Čejč, 41 minutes, timed at Násedlovice (:43, where the buses that start there join); back from Čejč 38 minutes. Three each way '
     'as they run: past Násedlovice 15:43, 16:43, 17:43, from Čejč 14:58, 15:58, 16:58.',
     leg(ZD, CE, knot=NM, knot_at=['15:43', '16:43', '17:43']), leg(CE, ZD, ['14:58', '15:58', '16:58']), window=['14:30', '18:00']),
 sim('655 Násedlovice', 480, 'Ždánice – Žarošice – Násedlovice, mlýn, 23 to 28 minutes; back 20 minutes. Four round trips as they run: Ždánice 14:45, 15:45, 16:50, 17:50, '
     'Násedlovice 15:46, 16:46, 17:46, 18:16.',
     leg(ZD, NM, ['14:45', '15:45', '16:50', '17:50'], notvia=[CE], skip=['16:10']), leg(NM, ZD, ['15:46', '16:46', '17:46', '18:16'], notvia=[CE]), window=['14:30', '18:30']),
 sim('655 + 109', 480, 'One bus: Ždánice 14:15 as 655 through Dražůvky to Čejč, on at 15:01 as 109 to Hodonín (15:24); then, as 109, Hodonín 15:47 to Čejč and back '
     'at 16:51 to Hodonín (17:14). The timetable does not say how it gets back to Ždánice; here it goes back without passengers.',
     leg(ZD, CE, '14:15', sp=107), leg8('109', CE, HO, sp=229, note='the bus runs on as 109'), leg8('109', HO, CE, '15:47', notvia=[BR]),
     leg8('109', CE, HO, '16:51', notvia=[BR]), empty(HO, ZD, 40), window=['14:00', '17:30']),
 sim('655 + 660', 480, 'One bus: Násedlovice 16:46 as 655 to Žarošice, on at 16:57 as 660 to Kyjov (17:23). The timetable does not say how it gets back; here it goes back '
     'to Násedlovice without passengers.',
     leg(NM, ZA, '16:46', sp=12), leg8('660', ZA, KY, sp=28, note='the bus runs on as 660'), empty(KY, NM, 25), window=['16:30', '18:00']))

CUR = '660'; DA = 'Dambořice'
line(CUR, [KY, 'Sobůlky', ZA, 'Uhřice, dolní zastávka', DA],
 'Kyjov – Sobůlky – Dražůvky – Žarošice – Uhřice – Dambořice. Dambořice :07 every hour, Kyjov 13:06, 14:06, 14:46, 15:56, 17:26, 18:41: typed as they run, five round '
 'trips in eight hours. The 17:26 and 18:41 from Kyjov stay at Dambořice (6 arrive there and 5 leave, 12:00-19:00): off the pattern. Through buses at Žarošice: Kyjov 15:11 runs on at 15:42 as 106 to Brno, and Brno 17:12 as 106 runs on at 18:00 as 660 to Kyjov: one bus, '
 '660 + 106. The 655 bus from Násedlovice runs on at 16:57 as 660 to Kyjov (card 655). Off the pattern: short trips to Dražůvky (14:31, back 14:54) and Uhřice (16:51, back 17:26).',
 sim('660', 480, 'Kyjov – Dambořice, 46 to 56 minutes; back 46 minutes.',
     leg(KY, DA, ['12:06', '13:06', '14:06', '14:46', '15:56']), leg(DA, KY, ['13:07', '14:07', '15:07', '16:07', '18:07']), window=['12:00', '18:30']),
 sim('660 + 106', 480, 'One bus: Kyjov 15:11 as 660 through Sobůlky and Dražůvky to Žarošice, on at 15:42 as 106 to Brno (16:27); Brno 17:12 as 106 to Žarošice, on at 18:00 '
     'as 660 to Kyjov (18:28). It waits at Žarošice 3 minutes each way.',
     leg(KY, ZA, '15:11', sp=143), leg8('106', ZA, BR, '15:42', sp=22, note='the bus runs on as 106'), leg8('106', BR, ZA, '17:12', sp=23), leg(ZA, KY, '18:00', sp=142, note='the bus runs on as 660'),
     window=['15:00', '18:30']))

CUR = '661'
line(CUR, [KY, 'Želetice', 'Násedlovice'],
 'Kyjov – Strážovice – Stavěšice – Nenkovice – Želetice – Násedlovice. Kyjov 14:27, 15:27, 18:27, Násedlovice 13:01 only. Every stop is on 106 or 655, so it has no '
 'Simutrans line of its own.')

CUR = '662'; SM = 'Svatobořice-Mistřín, Mistřín'
line(CUR, [KY, SM, 'Šardice', CE, 'Brumovice, železniční stanice', KO],
 'Kyjov – Svatobořice-Mistřín – Šardice – Hovorany – Čejč, and Kyjov – Mistřín – Terezín – Brumovice – Kobylí. To Kobylí Kyjov :39, Kobylí :39; to Čejč Kyjov :09 / :39, '
 'more out than back (at Čejč 7 arrive and 3 leave, 12:00-19:00). Through buses at Kobylí: Kyjov 13:04 on as 551 to Velké Pavlovice, back 13:58 as 551 and on at Kobylí as '
 '662 to Kyjov (14:50): 662 + 551. Off the pattern: Kobylí 12:39 and 18:39, Kyjov 11:39, the Čejč departures 15:09 and 16:09 that do not come back, and the short trips Čejč 14:10 to Kobylí, Kobylí 14:39 to Čejč, Čejč 16:21 to Šardice, Šardice 16:37 to Čejč and Čejč 17:21 to Mistřín.',
 sim('662 Kobylí', 480, 'Kyjov – Kobylí, 42 to 44 minutes; back 41 minutes. Three round trips as they run (Kyjov 11:39 and Kobylí 12:39, 18:39 off the pattern).',
     leg(KY, KO, ['14:39', '15:39', '17:39']), leg(KO, KY, ['13:39', '15:39', '16:39'], skip=['14:09']), window=['13:00', '18:00']),
 sim('662 Čejč', 480, 'Kyjov – Šardice – Hovorany – Čejč, 28 minutes; back 29 minutes. Timed at the rate back from Čejč, three each way as they run: Kyjov 13:39, 14:09, 16:39, '
     'back 14:51, 15:21, 17:51.',
     leg(KY, CE, ['13:39', '14:09', '16:39'], notvia=[KO]), leg(CE, KY, ['14:51', '15:21', '17:51'], notvia=[KO]), window=['13:30', '18:00']),
 sim('662 + 551', 480, 'One bus: Kyjov 13:04 as 662 to Kobylí, on as 551 to Velké Pavlovice (13:57), back at 13:58 as 551 and on at Kobylí as 662 to Kyjov (14:50).',
     leg(KY, KO, '13:04', sp=25), leg8('551', KO, VP, sp=136, note='the bus runs on as 551'), leg8('551', VP, KO, '13:58', sp=135, lay=1),
     leg(KO, KY, sp=28, note='the bus runs on as 662'), window=['12:30', '15:00']))

CUR = '663'; DK = 'Dubňany, kostel'
line(CUR, [HO, 'Dubňany, škola', 'Svatobořice-Mistřín, Mistřín', KY, DK],
 'Hodonín – Dubňany – Milotice, rozcestí – Svatobořice-Mistřín – Kyjov about every half hour with gaps (Hodonín 13:17 to 17:22, Kyjov :10 / :40 13:40 to 16:10), every quarter hour in the early afternoon '
 '(Hodonín also :02 / :32 13:32-14:32, Kyjov :25 / :55 13:25-14:25). Short trips Hodonín – Dubňany, kostel about every half hour, typed as they run. The 15:32 and 16:47 '
 'run on to the Kyjov railway station and the 18:13 starts there (Kyjov, pod nemocnicí and the station are on 666). Off the pattern: Hodonín 12:17, 12:47, 18:25, 19:22, Kyjov 12:10, 19:10.',
 sim('663', 480, 'Hodonín – Kyjov, 33 minutes each way. Eight each way as they run, about every half hour.',
     leg(HO, KY, ['13:17', '13:47', '14:47', '15:17', '15:32', '16:17', '16:47', '17:22']), leg(KY, HO, ['13:05', '13:40', '14:10', '14:40', '15:10', '15:40', '16:10', '17:10']), window=['13:00', '17:30']),
 sim('663 Dubňany', 480, 'Hodonín – Dubňany, kostel, 20 to 34 minutes; back 16 to 20 minutes. Eight each way as they run.',
     leg(HO, DK, ['13:52', '14:17', '14:42', '15:07', '15:42', '16:12', '17:12', '17:42'], notvia=[KY]),
     leg(DK, HO, ['13:43', '14:22', '14:37', '15:08', '15:38', '16:08', '16:53', '18:18'], notvia=[KY]), window=['13:30', '18:30']))

CUR = '664'; TO = 'Ratíškovice, rozcestí Tomáš'
line(CUR, [HO, 'Ratíškovice', 'Vacenovice', 'Milotice, škola', KY],
 'Hodonín – Ratíškovice – Vacenovice – Milotice – Vlkoš – Kyjov, about every half hour with no repeating minute. Three buses each way go by Ratíškovice, rozcestí '
 'Tomáš, Milotice, drůbežárna and the Kyjov airfield and glassworks, which have no other bus. The same buses run both roads; typed the way they run them '
 '(six buses): three buses on the main road only, and three that mix the roads (Hodonín 14:10 by Tomáš, back 14:56 by Tomáš, again 16:45, back 18:24; Kyjov 14:26 '
 'and Hodonín 15:05 by Tomáš, then Kyjov 16:14 and Hodonín 17:15; Hodonín 13:35, back 14:34, again 15:35, back 16:51 by Tomáš). One swap: in reality the Kyjov 18:24 '
 'is the bus of the 14:26 (after its 17:15 from Hodonín), and the 16:45 bus has no trip back; typed, the 16:45 bus takes the 18:24, so each line closes its own round '
 '(the same buses either way). Off the pattern: Hodonín 12:05, '
 '14:35 by Tomáš and Kyjov 15:04 (buses with no trip back in the afternoon), Hodonín 18:15, 19:15, Kyjov 12:14, 12:54.',
 sim('664', 480, 'Hodonín – Vacenovice – Milotice – Kyjov, 45 minutes each way. Five departures each way as they run, three buses.',
     leg(HO, KY, ['12:49', '13:05', '14:20', '14:50', '16:15'], notvia=[TO], only=['12:49', '13:05', '14:20', '14:50', '16:15']),
     leg(KY, HO, ['13:44', '13:54', '15:24', '15:44', '17:24'], notvia=[TO], only=['13:44', '13:54', '15:24', '15:44', '17:24']), window=['12:30', '17:30']),
 sim('664 Tomáš', 480, 'One bus as it runs: Hodonín 14:10 by rozcestí Tomáš, Milotice, drůbežárna and the airfield to Kyjov (38 minutes), back 14:56 the same way; '
     'Hodonín 16:45 by the main road (45 minutes), back 18:24 (in reality the 14:26 bus runs the 18:24; swapped, see the card).',
     leg(HO, KY, '14:10', via=[TO], only=['14:10']), leg(KY, HO, '14:56', via=[TO], only=['14:56']),
     leg(HO, KY, '16:45', notvia=[TO], only=['16:45']), leg(KY, HO, '18:24', notvia=[TO], only=['18:24']), window=['14:00', '19:00']),
 sim('664 Tomáš 2', 480, 'One bus as it runs: Kyjov 14:26 by Tomáš to Hodonín (38 minutes), back 15:05 by Tomáš; Kyjov 16:14 by the main road (45 minutes), back 17:15.',
     leg(KY, HO, '14:26', via=[TO], only=['14:26']), leg(HO, KY, '15:05', via=[TO], only=['15:05']),
     leg(KY, HO, '16:14', notvia=[TO], only=['16:14']), leg(HO, KY, '17:15', notvia=[TO], only=['17:15']), window=['14:00', '18:00']),
 sim('664 Tomáš 3', 480, 'One bus as it runs: Hodonín 13:35 by the main road to Kyjov (45 minutes), back 14:34; again 15:35, back 16:51 by Tomáš (38 minutes).',
     leg(HO, KY, '13:35', notvia=[TO], only=['13:35']), leg(KY, HO, '14:34', notvia=[TO], only=['14:34']),
     leg(HO, KY, '15:35', notvia=[TO], only=['15:35']), leg(KY, HO, '16:51', via=[TO], only=['16:51']), window=['13:30', '17:30']))

CUR = '665'; SA = 'Strážnice, autobusová stanice'
line(CUR, [KY, 'Vracov, obecní úřad', 'Bzenec, náměstí', SA],
 'Kyjov – Vracov – Bzenec – Strážnice, hourly: Kyjov :40, Strážnice :45 (12:45 to 16:45). Kyjov has 13:30 instead of 13:40 and no 16:40; the slot runs there anyway. The short trips Kyjov – Bzenec (13:50, 14:10, back 14:21, 14:39) and Strážnice – Bzenec, railway station '
 '(12:10, 13:10, back 12:30, 13:30) are off the pattern.',
 sim('665', 480, 'Kyjov – Strážnice, 38 minutes; back 35 minutes. Five each way as they run.', leg(KY, SA, ['12:40', '13:30', '14:40', '15:40', '17:40']), leg(SA, KY, ['12:45', '13:45', '14:45', '15:45', '16:45']), window=['12:30', '18:00']), anchor='15:00')

CUR = '666'; OS = 'Osvětimany'
line(CUR, [KY, 'Vlkoš', 'Žeravice, obecní úřad', 'Skalka', OS],
 'Kyjov – Kelčany – Ježov – Skalka – Vřesovice – Osvětimany, on several roads (through Vlkoš and Žeravice or straight). No repeating minute: typed as it runs, seven round trips '
 'in eight hours, timed at the Kyjov bus station; the line starts and ends at the railway station, as the :42 buses do. Off the pattern: Osvětimany 19:14 and Kyjov 14:23 to Ježov. Kyjov – Žeravice short trips are their own line.',
 sim('666', 480, 'Kyjov – Osvětimany, 24 to 40 minutes; back 24 to 47 minutes, by the commonest road.',
     leg('Kyjov, železniční stanice', OS, knot=KY, knot_at=['12:53', '13:23', '13:53', '14:53', '15:53', '17:23', '18:33']), leg(OS, 'Kyjov, železniční stanice', ['12:49', '13:35', '14:07', '15:23', '16:23', '17:09', '18:04'], core_to=KY, stops_via=['Vlkoš, Lidový dům', 'Kelčany, obecní úřad']), window=['12:30', '19:00']))

CUR = '667'
line(CUR, [KY, 'Moravany', 'Hýsly'],
 'Kyjov – Kostelec – Moravany – Hýsly – Kelčany – Kyjov, a loop of 27 minutes, about hourly: 12:59, 13:59, 14:24, 15:09, 16:09, 17:14, 18:34 (13:59 and 14:24 overlap, so two buses).',
 sim('667', 480, 'The loop from the Kyjov bus station, 27 minutes, seven times as it runs.', leg(KY, KY, ['12:59', '13:59', '14:24', '15:09', '16:09', '17:14', '18:34']), window=['12:30', '19:00']))

CUR = '668'; CL = 'Čeložnice'
line(CUR, [KY, 'Kostelec, točna', CL],
 'Kyjov – Kostelec – Čeložnice, hourly by one bus: Kyjov :53 (13:55), Čeložnice :23 from 15:23. Off the pattern: 13:08, 14:08, 18:33, and 17:13, 10 minutes before its slot.',
 sim('668', 60, 'Kyjov – Čeložnice, 13 to 14 minutes. One bus.', leg(KY, CL, 53), leg(CL, KY, 23)), anchor='16:00')

# ------------------------------------------------------------------------------------------------ Kyjov town lines (671, 672, 673)
CUR = '672'; NE, BS, LA, TR, BH = 'Kyjov, nemocnice', 'Kyjov, Bohuslavice, železniční stanice', 'Kyjov, Langobardská', 'Kyjov, Traktorka', 'Kyjov, Boršov, horní zastávka'
line(CUR, [NE, KY, BS, LA, BH],
 'Kyjov town lines 671, 672 and 673 are run in the afternoon by two buses that change number at Langobardská and Traktorka (a stop where one line only arrives and the next '
 'only leaves). Bus 1: 672 Boršov 13:10, the hospital – Bohuslavice shuttle 13:35 to 15:05, then 673 round Langobardská 15:50 and 671 Langobardská 16:20 to Boršov. '
 'Bus 2: 673 hospital 13:18 to Traktorka, back 14:15, out again 14:45, then 671 Traktorka 15:20 to Bohuslavice. As three separate lines they would need three buses; '
 'joined, two.',
 sim('672 + 673 + 671', 480, 'Bus 1, as it runs: Boršov 13:10 to the hospital (672), 13:35 to Bohuslavice, 14:05 back, 14:35 out, 15:05 to Langobardská, 15:50 round as 673, '
     '16:20 to Boršov as 671.',
     leg(BH, NE, '13:10', sp=225), leg(NE, BS, ['13:35'], sp=248), leg(BS, NE, '14:05', sp=227), leg(NE, BS, '14:35', sp=250), leg(BS, LA, '15:05', sp=229),
     leg8('673', LA, LA, '15:50', sp=352, note='the bus runs on as 673'), leg8('671', LA, BH, '16:20', sp=158, note='the bus runs on as 671'), window=['13:00', '17:00']),
 sim('673 + 671', 480, 'Bus 2, as it runs: hospital 13:18 to Traktorka (673), 14:15 back, 14:45 out, 15:20 from Traktorka to Bohuslavice as 671, back to the hospital without '
     'passengers.',
     leg8('673', NE, TR, '13:18', sp=342), leg8('673', TR, NE, '14:15', sp=344), leg8('673', NE, TR, '14:45', sp=348), leg8('671', TR, BS, '15:20', sp=154, note='the bus runs on as 671'),
     empty(BS, NE, 10), window=['13:00', '16:00']))
CUR = '671'; line(CUR, [BH, NE], 'Its afternoon trips 15:20 and 16:20 are on the card of 672 (the same buses). The 12:35, 12:50 and 18:18 are off the pattern; their stops are on those lines.')
CUR = '673'; line(CUR, [NE, TR], 'On the card of 672 (the same buses). The 17:23 from the bus station is off the pattern.')

# ------------------------------------------------------------------------------------------------ Hodonín town lines
CUR = '901'; BP, HR2 = 'Hodonín, Bažantnice penzion', 'Hodonín, hřbitov'
line(CUR, [BP, 'Hodonín, železniční stanice', HR2, HO],
 'Hodonín town line 1: Bažantnice – railway station – hospital – cemetery every half hour (Bažantnice :00 / :30, cemetery :00 / :30). Trips that start or end at the bus '
 'station run by the shopping centre (u cukrovaru) and Albert, which have no other bus: their own line. Na Pískách, a loop off Brněnská, is on eight trips at no regular '
 'minute (13:20, 14:51, 15:20, 15:41, 16:41, 18:20, 18:37, 18:40). Six of them are slots of the half-hourly rows, which take the straight road (13:00, 15:00 and 18:00 '
 'from the cemetery, 16:30 and 18:30 from Bažantnice, 15:23 from the bus station); the 14:40 from Bažantnice and the 18:20 from the cemetery, off the half-hourly '
 'pattern, go round by Na Pískách on their own line (901 Na Pískách), as they run.',
 sim('901', 30, 'Bažantnice, penzion – cemetery, 28 minutes; back 25 minutes.', leg(BP, HR2, 0), leg(HR2, BP, 0)),
 sim('901 autobusové nádraží', 480, 'Bus station – obchodní centrum u cukrovaru – Albert – Bažantnice – railway station – cemetery (35 minutes) and back the same way (33 minutes), twice each way as they run. The 15:23 and 18:53 are the 15:30 and '
     '19:00 of the half-hourly line from Bažantnice; the 15:00 and 18:00 from the cemetery are its :00 slots from the cemetery, the 18:20 is on 901 Na Pískách.',
     leg(HO, HR2, ['12:13', '14:13'], sp=39), leg(HR2, HO, ['12:40', '14:40'], sp=38), window=['12:00', '15:00']),
 sim('901 Na Pískách', 480, 'The two trips off the half-hourly pattern that go round by Brněnská and Na Pískách, as they run: Bažantnice 14:40 to the cemetery (33 minutes), '
     'the cemetery 18:20 to the bus station (37 minutes), then back to Bažantnice without passengers.',
     leg(BP, HR2, '14:40', sp=53, via=['Hodonín, Na Pískách'], only=['14:40']), leg(HR2, HO, '18:20', sp=64, via=['Hodonín, Na Pískách'], only=['18:20']),
     empty(HO, BP, 7), window=['14:00', '19:00']), anchor='16:00')

CUR = '902'; NF = 'Hodonín, Nesyt farma'
line(CUR, ['Hodonín, železniční stanice', NF], 'Hodonín town line 2: railway station – EHO – Nesyt, hourly 13:45 to 16:05 by one bus (station :45, Nesyt :05).',
 sim('902', 480, 'Railway station – Nesyt, farma, 15 minutes each way, three round trips as they run. One bus.', leg('Hodonín, železniční stanice', NF, ['13:45', '14:45', '15:45']), leg(NF, 'Hodonín, železniční stanice', ['14:05', '15:05', '16:05']), window=['13:30', '16:30']), anchor='14:30')

CUR = '903'
line(CUR, ['Hodonín, železniční stanice', 'Hodonín, Šumná'],
 'Hodonín town line 3: a loop from the railway station by Šumná, Brandlova and Janáčkova, in the afternoon only at 13:15. Its stops have no other bus.',
 sim('903', 480, 'The loop from the railway station, 21 minutes, at the real 13:15.', leg('Hodonín, železniční stanice', 'Hodonín, železniční stanice', '13:15'), window=['13:00', '14:00']))

# ------------------------------------------------------------------------------------------------ Hodonín regional
CUR = '911'
line(CUR, [HO, 'Rohatec, náměstí', SA, VE],
 'Hodonín – Rohatec – Sudoměřice – Strážnice – Vnorovy – Veselí nad Moravou, every half hour 12:50 to 15:20 from Hodonín (:20 / :50) and 13:39 to 15:39 from Veselí '
 '(:09 / :39), then 17:20 / 17:39. From 15:50 most Hodonín buses end at Strážnice (15:50, 16:20, 16:50, 18:20, back 16:30, 17:00): their own line at the rate back.',
 sim('911', 480, 'Hodonín – Veselí nad Moravou, 59 minutes each way. Seven each way as they run.',
     leg(HO, VE, ['12:50', '13:20', '13:50', '14:20', '14:50', '15:20', '17:20']), leg(VE, HO, ['13:04', '13:39', '14:09', '14:39', '15:09', '15:39', '17:39']), window=['12:30', '18:00']))

CUR = '912'; BZ = 'Bzenec, železniční stanice'
line(CUR, [HO, 'Ratíškovice', 'Vracov, obecní úřad', BZ],
 'Hodonín – Ratíškovice – Vacenovice – Vracov – Bzenec, railway station. Hodonín 12:10, 14:30, 15:10, 16:10, 17:20, Bzenec 13:03, 14:13, 15:13, 17:13. Every two hours fits '
 'Hodonín :10 in even hours and Bzenec :13 in odd hours with one bus; the others are off the pattern. The 18:17 from Bzenec runs on at Ratíškovice as 159 to Mutěnice '
 '(912 + 159).',
 sim('912', 120, 'Hodonín – Bzenec, 42 minutes each way. One bus.', leg(HO, BZ, '16:10'), leg(BZ, HO, '15:13')),
 sim('912 + 159', 480, 'One bus: Bzenec 18:17 as 912 to Ratíškovice, on at 18:37 as 159 through Dubňany to Mutěnice (19:04). The timetable does not say how it gets back; '
     'here it goes back to Bzenec without passengers.',
     leg(BZ, 'Ratíškovice', '18:17', sp=102), leg8('159', 'Ratíškovice', 'Mutěnice, škola', sp=32, note='the bus runs on as 159'), empty('Mutěnice, škola', BZ, 30), window=['18:00', '19:30']),
 anchor='16:00')

CUR = '913'; CK = 'Čejkovice, u kostela'
line(CUR, [HO, 'Dolní Bojanovice, horní zastávka', CK, CE],
 'Hodonín – Dolní Bojanovice – Starý Poddvorov – Čejkovice – Čejč, hourly: Hodonín :52, Čejč :24 (Hodonín 14:32 and Čejč 12:54, 14:54, 18:54 are off the pattern). Short trips Hodonín – '
 'Čejkovice: 12:52 and 14:10, back 14:04 and 14:44, their own line; 15:22 and 17:32 (more out than back), Čejč 12:24 and Hodonín – Dolní Bojanovice (13:47, back 14:03) are '
 'off the pattern; their stops are on the line.',
 sim('913', 480, 'Hodonín – Čejč, 44 minutes each way. Seven each way as they run.', leg(HO, CE, ['11:52', '13:52', '14:32', '14:52', '15:52', '16:52', '18:52']),
     leg(CE, HO, ['12:24', '12:54', '14:54', '15:24', '16:24', '17:24', '18:54']), window=['11:30', '19:30']),
 anchor='16:00')

CUR = '572'; LJ = 'Lanžhot, Jednota'
line(CUR, [BA, 'Lanžhot, Náměstí', 'Tvrdonice, náměstí', 'Moravská Nová Ves, železniční stanice', HO],
 'Břeclav – Kostice – Lanžhot – Tvrdonice – Týnec – Moravská Nová Ves – Mikulčice – Lužice – Hodonín, about every half hour in the afternoon, typed as it runs. '
 'Hodonín 12:18, 18:18, 19:18 and Břeclav 12:45, 17:45, 18:45 are off the pattern (evening buses going home and the hour before the eight typed hours). Short trips Břeclav – Lanžhot, Jednota and '
 '– Týnec are their own lines (Kostice, Břeclavská and kaplička and Lanžhot, Jednota have no other bus); Tvrdonice, MŠ trips are off the pattern.',
 sim('572', 480, 'Břeclav – Hodonín, 51 to 57 minutes each way. Eight each way as they run, about every half hour; the 16:20 and 17:20 start at náměstí TGM.',
     leg(BA, HO, ['13:45', '14:23', '14:57', '15:17', '15:47', '16:20', '16:45', '17:20'], stops_via=['Kostice, Břeclavská']), leg(HO, BA, ['13:18', '13:48', '14:18', '14:48', '15:18', '15:48', '16:18', '17:18']), window=['13:00', '18:00']),
 sim('572 Lanžhot', 480, 'Břeclav – Kostice – Lanžhot, Jednota, 12 minutes; back 10 minutes: Břeclav 14:32 and 15:02, Lanžhot 14:48 and 15:18 (16:02 off the pattern).',
     leg(BA, LJ, ['14:32', '15:02'], notvia=[HO]), leg(LJ, BA, ['14:48', '15:18'], notvia=[HO]), window=['14:30', '15:30']))

CUR = '159'; MU = 'Mutěnice, škola'; RA, RS = 'Ratíškovice', 'Rohatec, Soboňky'
line(CUR, [PO, CK, MU, DK, RA, RS],
 'Podivín – Velké Bílovice – Čejkovice – Mutěnice – Dubňany – Ratíškovice – Rohatec, in pieces. Mutěnice – Dubňany, kostel hourly from 16:09 (Mutěnice :11, Dubňany :30). '
 'Single rounds Mutěnice – Rohatec, Soboňky (13:01, back 14:14) and Mutěnice – Ratíškovice (14:09, back 14:53). Through buses: Podivín 15:16 to Čejkovice is the bus of 550, '
 '570 and 555 from Mikulov (card 570); Ratíškovice 18:37 to Mutěnice is the 912 bus from Bzenec (card 912). Off the pattern: Mutěnice 15:09 and Ratíškovice 15:53, '
 'Podivín 16:16 and 18:16 and Mutěnice 17:05 (stops on 556, 913, 109 and this line).',
 sim('159', 480, 'Mutěnice – Dubňany, kostel, 19 to 21 minutes each way, as they run: Mutěnice 15:09, 16:09, 17:11, 18:11, Dubňany 12:30, 14:59, 16:30, 17:30.',
     leg(MU, DK, ['15:09', '16:09', '17:11', '18:11'], notvia=[RS]), leg(DK, MU, ['12:30', '14:59', '16:30', '17:30'], notvia=[RS]), window=['12:00', '19:00']),
 sim('159 Rohatec', 480, 'Mutěnice 13:01 – Dubňany – Ratíškovice – Rohatec, Soboňky (42 minutes), back at 14:14 (42 minutes). One bus.',
     leg(MU, RS, '13:01'), leg(RS, MU, '14:14'), window=['13:00', '15:00']),
 anchor='17:00')

# ------------------------------------------------------------------------------------------------ Strážnice, Veselí nad Moravou
CUR = '920'; RJ, TL = 'Radějov', 'Tvarožná Lhota, Lučina'
line(CUR, [SA, RJ, TL],
 'Strážnice – Radějov – Tvarožná Lhota, one bus, in turn to Radějov (8 minutes) and on to Tvarožná Lhota, Lučina (17 minutes): Strážnice 13:00 Radějov, 13:40 Lučina, '
 '15:00 Radějov, 15:30 Lučina, 16:30 Radějov, 17:00 Lučina, typed as they run (every 90 holds only from 15:00 to 17:37; at every 90 the line would also leave at '
 '13:30, 14:00, 18:00 and 18:30, when no bus runs). Off the pattern: Strážnice 12:00 to Lučina, 14:30 and 19:00 to Radějov, the 13:51 from the school, Radějov 14:26 and 14:46 to Strážnice.',
 sim('920', 480, 'One line with Strážnice twice in its schedule: to Radějov and back, then to Tvarožná Lhota, Lučina and back. One bus, three rounds as it runs (13:00, 15:00, 16:30).',
     leg(SA, RJ, ['13:00', '15:00', '16:30'], notvia=[TL], only=['13:00', '15:00', '16:30']), leg(RJ, SA, ['13:16', '15:16', '16:46'], notvia=[TL], only=['13:16', '15:16', '16:46']),
     leg(SA, TL, ['13:40', '15:30', '17:00'], only=['13:40', '15:30', '17:00']), leg(TL, SA, ['14:07', '16:07', '17:37'], only=['14:07', '16:07', '17:37']), window=['12:30', '18:00']), anchor='16:00')

CUR = '931'
line(CUR, [VE, 'Hroznová Lhota, obecní úřad', 'Kněždub', 'Tvarožná Lhota', SA],
 'Veselí nad Moravou – Hroznová Lhota – Kněždub – Tvarožná Lhota – Strážnice, hourly: Veselí :19, Strážnice :37 (earlier :07). Off the pattern: Strážnice 12:07 to 15:07 '
 '(:07) and 13:58 from the school, Veselí 14:49.',
 sim('931', 60, 'Veselí – Strážnice, 35 minutes; back 37 minutes.', leg(VE, SA, 19), leg(SA, VE, 37)), anchor='16:00')

CUR = '930'; JA, HLZ, HLK, KZ = 'Javorník', 'Hroznová Lhota, zdravotní středisko', 'Hroznová Lhota, kostel', 'Kuželov, točna'
line(CUR, [VE, HLK, 'Lipov', 'Velká nad Veličkou', JA],
 'Veselí nad Moravou – Hroznová Lhota – Tasov – Lipov – Louka – Velká nad Veličkou – Javorník – Nová Lhota, about hourly with no repeating minute, typed as it runs. Most buses go '
 'on past Javorník to Nová Lhota (horní zastávka or Vápenky; the Vápenky mlýny are also on 932); the others turn at Javorník. Through buses at Hroznová Lhota with 940 to Kuželov: Veselí 11:49 and 14:50 on to Kuželov, Kuželov 12:24 and 17:38 on to Veselí, '
 'one bus with the 940 trips between (930 + 940). Off the pattern: the short trips to Velká nad Veličkou, Louka and Tasov and the Velká – Nová Lhota trips.',
 sim('930 Vápenky', 480, 'Veselí – Javorník – Petruchovy and Podhajské mlýny – Nová Lhota, mlýny – Vápenky, 68 to 74 minutes; back 63 to 68 minutes: Veselí 14:49, 17:56, Vápenky 14:07, 15:02.',
     leg(VE, 'Nová Lhota, Vápenky', ['14:49', '17:56']), leg('Nová Lhota, Vápenky', VE, ['14:07', '15:02']), window=['13:30', '18:30']),
 sim('930 Javorník', 480, 'Veselí – Velká nad Veličkou – Javorník, 41 to 49 minutes; back 34 to 50 minutes: Veselí 13:03, 14:19, 15:49, Javorník 14:06, 16:25, 17:20.',
     leg(VE, JA, ['13:03', '14:19', '15:49'], notvia=['Javorník, Petruchovy mlýny']), leg(JA, VE, ['14:06', '16:25', '17:20'], notvia=['Javorník, Petruchovy mlýny']), window=['13:00', '18:00']))

CUR = '940'
line(CUR, [KZ, 'Hrubá Vrbka, ZD', HLZ],
 'Kuželov – Hrubá Vrbka – Hroznová Lhota. One bus runs all its afternoon trips together with 930: Veselí 11:49 as 930 to Hroznová Lhota, on as 940 to Kuželov, back 12:24, on '
 'as 930 to Veselí; Veselí 14:50 as 930, on at 15:06 as 940 to Kuželov, 940 shuttles 15:38, 16:06, 16:31, 17:09, and Kuželov 17:38 on as 930 to Veselí (18:09).',
 sim('930 + 940', 480, 'One bus as it runs (the through stop Hroznová Lhota has no time where the bus runs straight on). The midday round (Veselí 11:49) repeats every 8 hours, so '
     'the line also leaves Veselí at 19:49, when no bus runs: the one departure of this line with no real trip, kept because the through round has to be typed whole.',
     leg8('930', VE, HLZ, '11:49', sp=13), leg(HLZ, KZ, sp=8, note='the bus runs on as 940'), leg(KZ, HLK, '12:24', sp=7), leg8('930', HLK, VE, sp=16, note='the bus runs on as 930'),
     leg8('930', VE, HLZ, '14:50', sp=103), leg(HLZ, KZ, '15:06', sp=42, note='the bus runs on as 940'), leg(KZ, HLZ, '15:38', sp=41), leg(HLZ, KZ, '16:06', sp=44),
     leg(KZ, HLZ, '16:31', sp=43, lay=0), leg(HLZ, KZ, '17:09', sp=46), leg(KZ, HLK, '17:38', sp=45), leg8('930', HLK, VE, sp=104, note='the bus runs on as 930'),
     window=['11:30', '18:30']))

CUR = '932'; SU, NLH = 'Suchov, točna', 'Nová Lhota, horní zastávka'
line(CUR, [VE, 'Blatnice pod Svatým Antonínkem, křižovatka', SU, NLH],
 'Veselí nad Moravou – Blatnice – Suchov – Nová Lhota. To Suchov, točna: Veselí 12:19, 13:29, 14:49, 16:19, 18:24, 19:24, back 12:52, 14:03, 15:52 (more out than back: at '
 'Suchov 6 arrive and 3 leave). On past Suchov to Nová Lhota, horní zastávka: Veselí 14:09, 15:19, back 15:05, 16:10; to Vápenky through the mlýny 17:19, back 18:07 (and 12:57). '
 'Typed by the real buses where the timetable links them (two buses): the Suchov rounds 13:29 and 14:49 (back 14:03 and 15:52) are one bus, and 12:19 / 12:52 '
 'are typed on the same bus, which is assumed: they are another operator\'s trips with no link to the 13:29 (12:19 turns at Suchov in the same minute as the 12:52; '
 'the records show only two buses on 932). One bus runs Nová Lhota 15:19, back 16:10, then Vápenky 17:19, back 18:07. The round Nová Lhota 14:09, back 15:05 is '
 'listed: every stop is on that line. Off the pattern: Veselí 16:19, 18:24 and 19:24 to Suchov (buses that stay there or come back after 19:00), Vápenky 12:57.',
 sim('932 Suchov', 480, 'Veselí – Suchov, točna, 24 to 33 minutes each way, one bus at the rate back: Veselí 12:19, 13:29, 14:49, Suchov 12:52, 14:03, 15:52 '
     '(12:19 / 12:52 on this bus is assumed, see above).',
     leg(VE, SU, ['12:19', '13:29', '14:49'], notvia=[NLH]), leg(SU, VE, ['12:52', '14:03', '15:52'], notvia=[NLH], lay=0), window=['12:00', '16:00']),
 sim('932 Vápenky', 480, 'One bus as it runs: Veselí 15:19 to Nová Lhota, horní zastávka (36 minutes), back 16:10 (45 minutes); Veselí 17:19 through '
     'Javorník and the Petruchovy and Podhajské mlýny to Nová Lhota, Vápenky (41 minutes), back 18:07 (39 minutes).',
     leg(VE, NLH, '15:19', only=['15:19']), leg(NLH, VE, '16:10', only=['16:10']), leg(VE, 'Nová Lhota, Vápenky', '17:19', only=['17:19']),
     leg('Nová Lhota, Vápenky', VE, '18:07', only=['18:07']), window=['15:00', '18:30']))

CUR = '933'; ZE = 'Žeravice, obecní úřad'; UO = 'Uherský Ostroh, Dyas'
line(CUR, [VE, 'Moravský Písek, obecní úřad', 'Domanín, obecní úřad', 'Syrovín', ZE],
 'Veselí nad Moravou – Moravský Písek – Domanín – Těmice – Syrovín – Žeravice. Veselí 13:12, 14:33, 15:32, Žeravice 12:16, 12:46, 14:32, 15:11, 16:06, 18:26 (at Žeravice 3 '
 'arrive and 6 leave, 12:00-19:00): timed at the rate into Žeravice, three each way. Off the pattern: Žeravice 12:16, 12:46, 15:11 and Těmice 18:32. The short round to Uherský Ostroh '
 '(13:03, back 13:24) is its own line: Hutník, Chaloupky, Břestek, Milokošť and Uherský Ostroh have no other bus.',
 sim('933', 480, 'Veselí – Žeravice, 40 minutes; back 36 to 53 minutes.', leg(VE, ZE, ['13:12', '14:33', '15:32']), leg(ZE, VE, ['14:32', '16:06', '18:26']), window=['13:00', '18:30']))

CUR = '934'
line(CUR, [VE, 'Bzenec, náměstí', 'Syrovín', ZE],
 'Veselí nad Moravou – Bzenec – Ořechov – Syrovín – Žeravice. Veselí 12:38, 13:35, 14:08, 14:48, 16:38, 18:38, Žeravice 12:35, 13:27, 15:22, 16:35, 17:37: typed as they run, '
 'five each way (14:08 off the pattern: at Žeravice it is the sixth bus in, and no bus leaves after it). Bzenec – Žeravice: Bzenec 16:10, Žeravice 15:07, one round (12:02 and 18:20 off the pattern). The short trips Bzenec – Domanín – '
 'Moravský Písek and Veselí – Bzenec are off the pattern; their stops are on the lines.',
 sim('934', 480, 'Veselí – Žeravice, 45 to 60 minutes; back 45 to 60 minutes.', leg(VE, ZE, ['12:38', '13:35', '14:48', '16:38', '18:38'], stops_via=['Ořechov']),
     leg(ZE, VE, ['12:35', '13:27', '15:22', '16:35', '17:37']), window=['12:30', '18:00']))

CUR = '935'; VV = 'Velká nad Veličkou, závod'
line(CUR, [KZ, 'Hrubá Vrbka, ZD', 'Malá Vrbka', VV],
 'Kuželov – Hrubá Vrbka – Malá Vrbka – Velká nad Veličkou: Kuželov 12:14, 13:04, 14:14, then :59 from 14:59 to 16:59 and 18:14; Velká nad Veličkou 12:30, 13:30, 14:25, '
 '15:25, 16:25, 17:27, 19:27. Typed as they run, seven each way, two buses (the records show two regular buses on 935). Read every 60 the line needed one bus but typed '
 'five departures with no bus.',
 sim('935', 480, 'Kuželov – Velká nad Veličkou, 26 minutes each way. Seven each way as they run.',
     leg(KZ, VV, ['12:14', '13:04', '14:14', '14:59', '15:59', '16:59', '18:14']), leg(VV, KZ, ['12:30', '13:30', '14:25', '15:25', '16:25', '17:27', '19:27']), window=['12:00', '20:00']), anchor='16:00')

CUR = '910'; VEn = VE
line(CUR, [HO, 'Sudoměřice, obecní úřad', SA, VE],
 'IDS JMK 910 Hodonín – Skalica – Strážnice – Veselí nad Moravou; it runs through Slovakia (Holíč, Skalica), here only its Czech stops: Hodonín, Anenská and from '
 'Sudoměřice on. Every two hours: Hodonín :16 and Veselí :39 in even hours.',
 sim('910', 120, 'Hodonín – Sudoměřice – Strážnice – Veselí nad Moravou, 63 minutes each way (the Slovak part included).', leg(HO, VE, '16:16', core_to=SA), leg(VE, HO, '16:39')))

# ------------------------------------------------------------------------------------------------ Břeclav town lines
CUR = '561'; CNV = 'Břeclav, Charvátská Nová Ves, Obránců míru'
line(CUR, [BA, 'Břeclav, Poštorná, kostel', CNV],
 'Břeclav town line 561: bus station – Poštorná – Charvátská Nová Ves, about every half hour with no repeating minute, typed as it runs. In the early afternoon the '
 'buses run from and to Gumotex instead: their own line. Off the pattern: bus station 17:40, Charvátská Nová Ves 18:50.',
 sim('561', 480, 'Bus station – Charvátská Nová Ves, Obránců míru, 14 minutes; back 13 minutes. Eight each way as they run.',
     leg(BA, CNV, ['12:10', '12:40', '13:00', '13:55', '15:40', '16:10', '16:40', '17:05'], notvia=[GU]), leg(CNV, BA, ['12:35', '12:55', '15:05', '15:39', '16:00', '16:35', '17:05', '18:05'], notvia=[GU]), window=['12:00', '18:30']),
 sim('561 Gumotex', 480, 'Gumotex – bus station – Charvátská Nová Ves, 18 minutes; back to Gumotex 16 minutes. Four each way as they run.',
     leg(GU, CNV, ['14:16', '14:36', '15:06', '18:06']), leg(CNV, GU, ['13:30', '14:10', '14:45', '17:35']), window=['13:00', '18:30']))

CUR = '562'; MH = 'Břeclav, Městský hřbitov'
line(CUR, [MH, BA, CNV], 'Břeclav town line 562: town cemetery – Poštorná – Charvátská Nová Ves, hourly: cemetery :20, Charvátská Nová Ves :55 (2 minutes after arriving).',
 sim('562', 60, 'Cemetery – Charvátská Nová Ves, 33 minutes; back 34 minutes.', leg(MH, CNV, 20), leg(CNV, MH, 55, lay=2)))

CUR = '563'; FO = 'Břeclav, Poštorná, FOSFA'
line(CUR, [BA, FO],
 'Břeclav town line 563: bus station – Poštorná, FOSFA. The buses of 568 come out to FOSFA by their road and go back as 563 (13:55 / 14:20, 15:05 / 15:50, 16:05 / 16:27, '
 '17:15 / 17:40). Everyone gets off at FOSFA, and joined they need as many buses as apart, so they are typed apart: those four 563 trips are the line 563 FOSFA (its bus '
 'comes out to FOSFA without passengers), the 568 trips are on the card of 568. At 16:27 the real bus changes number at FOSFA in the minute it arrives. '
 'The rest of 563 is typed as it runs: bus station 12:58, 13:23, 14:38, 18:00, FOSFA 13:10, 13:40, 14:50, 18:20.',
 sim('563', 480, 'Bus station – FOSFA, 12 to 16 minutes each way. As it runs.', leg(BA, FO, ['12:58', '13:23', '14:38', '18:00']), leg(FO, BA, ['13:10', '13:40', '14:50', '18:20']),
     window=['12:30', '18:30']),
 sim('563 FOSFA', 480, 'FOSFA – bus station, 12 minutes, the four trips the 568 buses run back (14:20, 15:50, 16:27, 17:40); out to FOSFA without passengers.',
     empty(BA, FO, 12), leg(FO, BA, ['14:20', '15:50', '16:27', '17:40'], only=['14:20', '15:50', '16:27', '17:40']), window=['13:30', '18:00']))
CUR = '568'
line(CUR, [BA, FO],
 'Bus station – Jana Skácela – Hraniční – Poštorná, FOSFA: 13:55, 15:05, 16:05, 17:15. The buses go back as 563 (card of 563); everyone gets off at FOSFA, and joined '
 'they need as many buses as apart, so the lines are apart. At 16:27 the real bus changes number at FOSFA in the minute it arrives (the 16:05 arrives at 16:27). '
 'The 12:08 from FOSFA is off the pattern.',
 sim('568', 480, 'Bus station – FOSFA by Jana Skácela and Hraniční, 22 minutes, four times as they run; back to the bus station without passengers.',
     leg(BA, FO, ['13:55', '15:05', '16:05', '17:15'], only=['13:55', '15:05', '16:05', '17:15']), empty(FO, BA, 12), window=['13:30', '18:00']))

CUR = '564'; SBL = 'Břeclav, Stará Břeclav, křižovatka Ladná'
line(CUR, [MH, 'Břeclav, náměstí TGM městský úřad', SBL],
 'Břeclav town line 564: town cemetery – náměstí TGM – Stará Břeclav, one bus every hour: cemetery :46, Stará Břeclav :13, turning there in the same minute.',
 sim('564', 60, 'Cemetery – Stará Břeclav, křižovatka Ladná, 27 minutes; back 26 minutes.', leg(MH, SBL, 46), leg(SBL, MH, 13, lay=0)))

CUR = '565'
line(CUR, [MH, 'Břeclav, Sovadinova', SBL],
 'Břeclav town line 565: town cemetery – Sovadinova – Stará Břeclav, one bus every hour: cemetery :30, Stará Břeclav :45, turning there in the same minute. '
 'The 14:12 from the cemetery and the trips from or to the bus station are off the pattern.',
 sim('565', 60, 'Cemetery – Stará Břeclav, 15 minutes; back 21 minutes.', leg(MH, SBL, 30), leg(SBL, MH, 45, lay=0)))

CUR = '566'; VT = 'Břeclav, Poštorná, Valtická točna'
line(CUR, [BA, VT, MH],
 'Břeclav town line 566: bus station – Poštorná, Valtická, hourly from 15:35 by one bus (bus station :35, Valtická :50), turning there in the same minute. Off the pattern: '
 'the earlier trips at other minutes (12:45, 13:13, 14:50, back 12:00, 13:00, 14:35, 15:05; the 13:35 is on its slot) and the trips to and from the cemetery and Gumotex.',
 sim('566', 60, 'Bus station – Poštorná, Valtická točna, 15 minutes; back 13 minutes. One bus.', leg(BA, VT, 35, notvia=[MH]), leg(VT, BA, 50, lay=0, notvia=[MH, GU])), anchor='16:00')

CUR = '567'
line(CUR, [BA, VT],
 'Břeclav town line 567: bus station – Poštorná, Valtická, one bus every half hour: bus station :22 / :52 from 15:22, Valtická :06 / :36; it turns there in the same minute. '
 'Off the pattern: the :11 / :41 trips 13:41 to 14:41 and their returns, and 18:05, 18:40 (the 12:22 and 13:22 are on its slots).',
 sim('567', 30, 'Bus station – Poštorná, Valtická točna, 14 minutes; back 15 minutes. One bus.', leg(BA, VT, 22), leg(VT, BA, 6, lay=0)), anchor='16:00')

CUR = '569'
line(CUR, [SBL, 'Břeclav, Poštorná, kostel', CNV],
 'Břeclav town line 569: Stará Břeclav – Poštorná – Charvátská Nová Ves, about hourly: Stará Břeclav :01 (14:11, 15:15, 18:17), Charvátská Nová Ves :25 (13:15, 17:19).',
 sim('569', 480, 'Stará Břeclav – Charvátská Nová Ves, 23 to 30 minutes; back 23 to 32 minutes. Seven each way as they run.',
     leg(SBL, CNV, ['12:01', '13:01', '14:11', '15:15', '16:01', '17:01', '18:17']), leg(CNV, SBL, ['12:25', '13:15', '14:40', '15:25', '16:25', '17:19', '18:25']), window=['12:00', '19:00']))

# roads of single typed trips that differ from the stop list the row follows (audit-path.txt): said on the card
ROADS = {
 '585': 'Towards Mikulov the 13:11, 14:11 and 16:03 go through the town by poliklinika, Bezručova and Žižkova; the row takes the road of the other trips.',
 '109': 'The 17:14 from Brno, the 17:10 from Čejč and the Klobouky 13:45 and 15:16 go round by Borkovany (Štoček, Borkovany, Tomášov); the rows take the straight road, '
        'and Borkovany is on the 109 row from Hodonín.',
 '655': 'The 14:45 and 15:45 from Ždánice go round by Dražůvky (also on 106 and 660).',
 '660': 'The 14:46 from Kyjov goes by Žarošice, škola and Zdravá Voda, osada.',
 '663': 'The 13:52 to Dubňany goes round by the učiliště and Jarohněvice.',
 '666': 'The rows follow the road through Vlkoš and Žeravice; the 13:23, 14:42 and 18:33 from Kyjov go straight, the 13:35 from Osvětimany ends at the railway '
        'station without the Brandlova estate.',
 '901': 'The 13:00, 15:00 and 18:00 from the cemetery, the 16:30 and 18:30 from Bažantnice and the 15:23 from the bus station go round by Brněnská and Na Pískách; '
        'their rows take the straight road.',
 '911': 'The 13:20 from Hodonín goes by R. Filipa sídliště and Strážnice, Úprkova.',
 '572': 'Towards Hodonín the row takes the road by Kostice, Břeclavská, as the 14:23 to 15:47 do; the 13:45, 16:20, 16:45 and 17:20 go through the centre of Lanžhot, '
        'which the row towards Břeclav serves. The Týnec 13:11 also goes through the centre of Lanžhot and by Gumotex.',
 '930': 'The 17:56 to Vápenky also calls at Nová Lhota, dolní and horní zastávka.',
 '932': 'The 14:03 from Suchov goes round by Boršice u Blatnice.',
 '933': 'The 14:33 starts at Hutník u školy and goes by Uherský Ostroh (the 933 Uherský Ostroh round serves those stops).',
 '934': 'The 13:35 and 16:38 from Veselí and the 15:22 from Žeravice go by Domanín, ZD and obecní úřad (also on 933).'}
for L_, t_ in ROADS.items(): LINES[L_]['note'] += ' ' + t_
# card texts after the independent review of 18 Dec 2026 (they replace the first wording of these cards)
NOTE = {
 '109': 'Brno – Telnice – Klobouky u Brna – Čejč – Mutěnice – Hodonín. Hourly Brno :14 – Hodonín :17 through. Brno – Čejč 13:44 to 16:44 and back 14:00 to 17:10 (four each way, '
        'as they run). Hodonín – Čejč shuttles (BDS-BUS): Hodonín 15:47 and back 16:51 are run by the 655 bus from Ždánice (card 655, 655 + 109). The round Hodonín 14:47, '
        'back 15:51 is listed: every stop is on the hourly line and on 655 + 109. Hodonín 12:47 and 16:47 go out to Čejč and do not come back (at Čejč 4 arrive, 2 leave): '
        'off the pattern. Four trips run through Čejč under one number: Brno 11:44 to Hodonín with its bus back at 13:47 (before the model hours; typed it would repeat at 19:44 with no bus), and Brno 17:44 and 18:44 to '
        'Hodonín (evening buses going to Hodonín): all four off the pattern, their stops are on the hourly line. The other Brno – Čejč and Čejč – Hodonín trips are separate trips in the timetable, so they are typed '
        'apart. Brno – Klobouky u Brna short trips: 10 arrive at Klobouky and 5 leave; five each way as they run, 16:34, 17:04 and 17:34 off. Through buses: Brno 14:34 and '
        '15:39 run on at Klobouky as 551 to Kobylí (109 + 551); the Čejč 15:01 to Hodonín is the 655 bus from Ždánice, which then runs Hodonín 15:47 and Čejč 16:51 (655 + 109).',
 '159': 'Podivín – Velké Bílovice – Čejkovice – Mutěnice – Dubňany – Ratíškovice – Rohatec, in pieces. Mutěnice – Dubňany, kostel as it runs: Mutěnice 15:09, 16:09, 17:11, '
        '18:11, Dubňany 12:30, 14:59, 16:30, 17:30. The Rohatec round (13:01, back 14:14) is its own line (Rohatec, Kolonie, rozcestí k železniční stanici has no other bus). '
        'The Ratíškovice round (Mutěnice 14:09, back 14:53) and the 15:53 are off the pattern: their stops are on this line, 664 and 912. Through buses: Podivín 15:16 to '
        'Čejkovice is the bus of 550, 570 and 555 from Mikulov (card 570); Ratíškovice 18:37 to Mutěnice is the 912 bus (card 912). Podivín 16:16, 18:16 and Mutěnice 17:05 '
        'are off the pattern (stops on 556, 913, 109 and this line).',
 '913': 'Hodonín – Dolní Bojanovice – Starý Poddvorov – Čejkovice – Čejč, seven each way as they run (Hodonín 11:52 to 18:52, Čejč 12:24 to 18:54). The short trips Hodonín – '
        'Čejkovice (12:52, 14:10, 15:22, 17:32, back 14:04, 14:44) and Hodonín – Dolní Bojanovice (13:47, back 14:03) are listed: every stop is on the line.',
 '902': 'Hodonín town line 2: railway station – EHO – Nesyt, three round trips 13:45 to 16:05 by one bus, typed as they run. The records show bus 1BS1900 on 901 and 902 on '
        'the same day; joined and apart need the same buses, so they stay apart.',
 '903': 'Hodonín town line 3: a loop from the railway station by Šumná, Brandlova and Janáčkova, in the afternoon only at 13:15; its stops have no other bus. The records show '
        'bus 2BL5048 on 901 and 903 on the same day; joined and apart need the same buses, so they stay apart.',
 '665': 'Kyjov – Vracov – Bzenec – Strážnice, five round trips as they run: Kyjov 12:40, 13:30, 14:40, 15:40, 17:40, Strážnice 12:45 to 16:45 at :45. The short trips Kyjov – '
        'Bzenec (13:50, 14:10, back 14:21, 14:39) and Strážnice – Bzenec, railway station (12:10, 13:10, back 12:30, 13:30) are off the pattern.',
 '540': 'Mikulov – Dolní Dunajovice – Perná – Dolní Věstonice – Strachotín – Hustopeče, eight each way as they run: Hustopeče :01 and 14:31, Mikulov 12:07, 13:27, 14:27 and '
        ':12 from 14:12 (at Mikulov 8 arrive and 8 leave, 12:00-19:00: the 13:27 comes back as the Hustopeče 14:31). Every 60 fails Step 4 at Mikulov (four real departures '
        'in the model hours against two slots), so the line is typed as it runs. Dolní Dunajovice, Jednota is on the row towards Mikulov (16:01, 18:01).',
 '933': 'Veselí nad Moravou – Moravský Písek – Domanín – Těmice – Syrovín – Žeravice. Veselí 13:12, 14:33, 15:32, Žeravice 14:32, 16:06, 18:26: three each way as they run '
        '(at Žeravice 3 arrive and 6 leave). Off the pattern: Žeravice 12:16, 12:46, 15:11 and Těmice 18:32. The round Hutník u školy 13:03 – Uherský Ostroh, Dyas and back '
        '13:24 is listed: Chaloupky, Břestek, Milokošť and Uherský Ostroh are on line 956 of the Uherskohradišťsko sheet (paused design); Veselí, Hutník u školy (two trips) '
        'is on the To check list.',
 '911': 'Hodonín – Rohatec – Sudoměřice – Strážnice – Vnorovy – Veselí nad Moravou, seven each way as they run (every half hour 12:50 to 15:20 from Hodonín and 13:04 to '
        '15:39 from Veselí, then 17:20 / 17:39). From 15:50 the Hodonín buses end at Strážnice (15:50, 16:20, 16:50, 18:20, back 16:30, 17:00): listed, every stop is on the line. '
        'Off the pattern: Hodonín 13:20 to Strážnice, Úprkova (a second bus at that minute) and Strážnice, Úprkova 14:00 to Hodonín, and the short trips '
        'Hodonín – Rohatec, Soboňky (Hodonín 12:50, back 13:15; Hodonín 19:20, back 19:45), on the stops of this line.',
 '668': 'Kyjov – Kostelec – Čeložnice, hourly by one bus: Kyjov :53 (13:55), Čeložnice :23 from 15:23. The 17:23 slot is the real 17:13 (10 minutes later; To check). '
        'Typed slots with no real bus: Čeložnice 13:23, 14:23, 18:23, Kyjov 17:53, 18:53. Off the pattern: 13:08, 14:08, 18:33.',
 '174': 'Mikulov – Březí – Novosedly – Drnholec – Hrušovany nad Jevišovkou, two buses with no repeating minute: Mikulov 14:12, 15:07, 17:17, 18:07, Hrušovany 12:51, 15:08, 16:01, '
        '18:11, four round trips as they run (the 15:08 starts at Lidická VÚPP). Off the pattern: the Jevišovka round 13:07 / 13:48. Drnholec 19:45 – Nový Přerov is the bus '
        'of 530 from Vranovice running on; 530 runs every hour on the Brno-venkov sheet, so the two stay apart, and this line has no bus at Drnholec then: the trip is listed '
        '(Nový Přerov is on the line).',
}
for L_, t_ in NOTE.items(): LINES[L_]['note'] = t_
for L_, t_ in {'106': ('at Kyjov 7 arrive and 4 leave', 'at Kyjov 5 arrive and 4 leave')}.items(): LINES[L_]['note'] = LINES[L_]['note'].replace(*t_)
EXTRA = {
 '572': ' The row towards Hodonín serves Kostice, Břeclavská and kaplička; the Týnec short trips (Břeclav 12:40, 14:47, back 13:11, 15:11) are listed, every stop is on the line.',
 '934': ' The Bzenec – Žeravice trips (12:02, 16:10, 18:20, back 15:07) are listed: every stop is on this line and on 665 and 912.',
 '666': ' The Kyjov – Žeravice short trips (14:53, 16:42, back 13:01, 15:17) are listed: every stop is on the line.',
 '930': ' The Nová Lhota, horní zastávka trips (16:56, 18:56, back 18:10) are listed: their stops are on 932.',
 '663': ' The quarter-hour buses of the early afternoon (Hodonín 13:32, 14:02, 14:32, Kyjov 13:25, 13:55, 14:25) are listed: every stop is on the line.',
 '910': ' The 14:16 from Hodonín ends at Strážnice; the every-two-hours slot runs on to Veselí anyway (approximate, on that slot only).',
 '901': ' The records show 1BS1900 on 901 and 902 and 2BL5048 on 901 and 903 on the same day; joined and apart need the same buses, so they stay apart.'}
for L_, t_ in EXTRA.items(): LINES[L_]['note'] += t_
for L_, a_, b_ in (('556', "Off the pattern: the peak extras Hodonín 14:26 and 15:26 and Podivín 12:45 and 14:45, and", "Off the pattern: Hodonín 14:26 and 15:26, Podivín 12:45 and 14:45 (peak extras), and"),):
    LINES[L_]['note'] = LINES[L_]['note'].replace(a_, b_)
# ghost slots of the interval rows, 13:00-19:00, from the last run's schedule.json (rerun twice after a design change)
EXN = {L_: f' Typed exactly (13:00-19:00) it would need {n_} buses.' for L_, n_ in (('571', 3), ('912', 3), ('566', 2), ('542', 5))}
EXN.update({L_: f' Typed exactly it would not balance ({t_} real departures 13:00-19:00), so the interval stays.' for L_, t_ in (('570', '6 out, 5 back'),
 ('550', '4 out, 6 back'), ('931', '7 out, 8 back'), ('106', '9 out, 5 back'), ('901', '12 out, 13 back'), ('920', '5 / 5 / 3 / 3'), ('567', '11 each way, more than 8 slots'), ('573', '5 out, 4 back'), ('556', '4 out, 5 back'))})
_sp = os.path.join(ROOT, 'data', 'derived', 'schedule.json')
if os.path.exists(_sp):
    _S = json.load(open(_sp, encoding='utf-8'))
    for L_, x_ in _S.items():
        if L_.startswith('_') or L_ not in LINES or L_ == '668': continue
        gh = []
        for s_ in x_['sim']:
            if s_['every'] >= 480: continue
            for g_ in s_['legs']:
                if g_['untimed']: continue
                for t0 in range(780, 1140):
                    if t0 % s_['every'] in g_['real'] and not any(abs(t['d'] - t0) <= 3 for t in g_['trips']):
                        gh.append(f"{g_['fr'].split(', ')[-1]} {t0 // 60}:{t0 % 60:02d}")
        if gh: LINES[L_]['note'] += ' Approximate: typed slots with no real bus 13:00-19:00: ' + ', '.join(gh) + '.' + EXN.get(L_, '')
c['lines'] = LINES
c['owner_checks'] = [
 ['933', 'Veselí nad Moravou, Hutník u školy has two trips a day (13:03 and 14:28 start there) and no other bus; every other stop of the 13:03 round is on 933 or on 956 (Uherskohradišťsko).', 'a line Hutník u školy – Uherský Ostroh, Dyas and back every 480 (13:03 / 13:24), 1 bus.'],
 ['668', 'The 17:23 slot from Čeložnice stands for the real 17:13.', 'type 668 as it runs every 480 (Kyjov 13:55, 14:53, 15:53, 16:53, 18:33, Čeložnice 13:08, 14:08, 15:23, 16:23, 17:13), 2 buses instead of 1.']]
c['owner_checks_note'] = 'no other choice is open'      # every choice here is settled by a rule (exact beats approximate, outstation rate, through always joined, switching only when it saves a bus)
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable; Hodonín and Kyjov town lines from their versions valid 13-31 Dec 2026.'],
 ['in', '001910 Hodonín – Skalica – Veselí nad Moravou and the coach 000446', 'Only their Czech stops are typed.']]
c['unmodelled'] = {
 '000446': 'International coach Jablonec – Praha – Brno – Ukraine: no stop in okres Břeclav or Hodonín (its Czech stops are Jablonec, Mladá Boleslav, Praha and Brno); moved off this sheet, to be placed with Brno.',
 '545': 'MHD Hustopeče: one school trip a day (7:25), nothing in the afternoon.',
 '904': 'Hodonín town line 4: two round trips before 6:00 and after 22:00 (Kapřiska), nothing in the daytime.',
 '661': 'Kyjov – Strážovice – Stavěšice – Nenkovice – Želetice – Násedlovice, four afternoon trips (Násedlovice 13:01; Kyjov 14:27, 15:27, 18:27): '
        'every stop has 106 (Strážovice to Želetice) or 655 (Násedlovice), so it is listed, not a line.'}
EX = lambda why, *ss: {s_: why for s_ in ss}
c['coverage_exceptions'] = {
 **EX('A roadside stop of the village on one or two afternoon trips; the village has the line all afternoon.', 'Zaječí, škola', 'Rakvice, rozcestí 1.0', 'Rakvice, Trkmanský dvůr rozcestí',
      'Pavlov, R.Gajdoše', 'Mikulov, Mušlov', 'Žarošice, Zdravá Voda, osada', 'Svatobořice-Mistřín, železniční stanice', 'Dubňany, Horní Huť'),
 **EX('A school stop served only by school-time trips; the town or village has its lines at the other stops all afternoon.', 'Tvrdonice, MŠ', 'Strážnice, škola', 'Strážnice, ZŠMK',
      'Strážnice, Úprkova', 'Drnholec, škola', 'Bučovice, u školy', 'Rohatec, u školy', 'Lipov, škola', 'Ježov, škola'),
 **EX('In Uherský Ostroh, on three 933 trips in the afternoon (13:16, 14:43, 18:43): on line 956 of the Uherskohradišťsko sheet (paused design).', 'Uherský Ostroh, náměstí', 'Uherský Ostroh, most'),
 **EX('On five 933 trips in the afternoon (at Chaloupky 13:09, 13:26, 13:31, 14:34, 18:34): on line 956 of the Uherskohradišťsko sheet (paused design).', 'Uherský Ostroh, Dyas', 'Veselí nad Moravou, Milokošť', 'Veselí nad Moravou, Břestek', 'Veselí nad Moravou, Chaloupky'),
 **EX('Two trips a day start here (13:03, 14:28); on the To check list (a line would cost 1 bus).', 'Veselí nad Moravou, Hutník u školy'),
 **EX('Coach 000446, moved off this sheet (no stop in the two okresy).', 'Jablonec nad Nisou, autobusové nádraží', 'Mladá Boleslav, autobusová stanice', 'Praha, ÚAN Florenc')}
# Card texts after the 2-minute turns (19 Dec 2026): the bus counts and the same-minute turns the cards named
TXT2 = {
 ('555', '555 Boří Dvůr'): [('The bus turns in the same minute, as in the timetable.', 'The timetable turns the bus at Boří Dvůr in the same minute; with 2 minutes there it takes two buses.')],
 ('563', '563'): [('As it runs.', 'As it runs; the 13:23 leaves the bus station a minute after the 13:10 from FOSFA arrives, so with 2 minutes there it takes three buses.')],
 ('567', '567'): [(' One bus.', ' Two buses: at the bus station the timetable turns the bus in 1 minute; with 2 minutes there one bus is not enough (at Valtická it runs round the turning loop in the same minute).')],
 ('567', None): [('one bus every half hour', 'every half hour')],
 ('574', '574 Rakvice'): [('One bus as it runs:', 'As the bus runs:'), ('the bus turns at Rakvice in one minute, as in the timetable', 'the timetable turns it at Rakvice in one minute; with 2 minutes there the line takes two buses')],
 ('574', None): [('Two buses, typed the way they run (each operator its own)', 'Typed the way the two buses run (each operator its own; three buses in the game, as one turn at Rakvice is too short)')],
}
for (L_, sn_), reps_ in TXT2.items():
    o_ = LINES[L_] if sn_ is None else next(x for x in LINES[L_]['sim'] if x['name'] == sn_)
    k_ = 'note' if sn_ is None else 'why'
    for a_, b_ in reps_:
        if not a_: o_[k_] += b_; continue
        assert a_ in o_[k_], (L_, sn_, a_); o_[k_] = o_[k_].replace(a_, b_, 1)
# Switching joins recounted with 2-minute turns (coordinator round 3, 19 Dec 2026)
TXT3 = {
 ('672', '672 + 673 + 671'): [('', ' A switching join (no IDS JMK vehicle block where the number changes, everyone changes): joined 2 buses with 673 + 671, apart 4 (672 one, 673 two, 671 one), counted with 2-minute turns, so joined.')],
 ('672', '673 + 671'): [('', ' A switching join (no IDS JMK vehicle block where the number changes, everyone changes): joined 2 buses with 672 + 673 + 671, apart 4 (672 one, 673 two, 671 one), counted with 2-minute turns, so joined.')],
 ('672', None): [('As three separate lines they would need three buses; joined, two.', 'As three separate lines they would need four buses; joined, two (counted with 2-minute turns).')],
}
for (L_, sn_), reps_ in TXT3.items():
    o_ = LINES[L_] if sn_ is None else next(x for x in LINES[L_]['sim'] if x['name'] == sn_)
    k_ = 'note' if sn_ is None else 'why'
    for a_, b_ in reps_:
        if not a_: o_[k_] += b_; continue
        assert a_ in o_[k_], (L_, sn_, a_); o_[k_] = o_[k_].replace(a_, b_, 1)
# Turns (coordinator ruling, 19 Dec 2026): a turn is at least 2 minutes unless the terminus is a loop the bus runs through or the IDS JMK
# feed (28 Sep, the same trips on 15 Dec) shows the real bus making it. These departures turned in 0-1 minutes with no such evidence
# (scratch fixer2/turns.md): they wait at least 2 minutes and the line's bus count follows (05_schedule).
TURN2 = [
 ('555', '555 Boří Dvůr', 1, 'Valtice, Boří Dvůr'),
 ('563', '563', 0, 'Břeclav, autobusové nádraží'),
 ('567', '567', 0, 'Břeclav, autobusové nádraží'),
 ('574', '574 Rakvice', 1, 'Rakvice, kostel')]
for L_, sn_, i_, fr_ in TURN2:
    g_ = next(x for x in LINES[L_]['sim'] if x['name'] == sn_)['legs'][i_]
    assert g_['fr'] == fr_ and not g_.get('untimed'), (L_, sn_, i_, g_['fr'])
    g_['lay'] = 2
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

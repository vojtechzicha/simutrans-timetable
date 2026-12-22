"""The line designs of the Břeclavsko · Hodonínsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 and the joined-lines rule of 18 Dec 2026 (timetable of Tue 15 Dec 2026); the reasoning per
line is in method-check-2026-12-18.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.

Through buses (passengers stay on, only the number changes) come from the IDS JMK GTFS of 28 Sep 2026 (block_id, the second trip leaving
12:00-20:00), each checked against the 15 Dec trips (same trip numbers, same minutes or within 2 min, same stops): see THROUGH below.
Redesigned on 22 Dec 2026 (KB rule "Simplified cards"; second pass: every line that typed fewer departures than reality both ways); the reasoning is in
method-check-2026-12-22.md (its last section: the thin places corrected after the first publishing). Edit and rerun scripts/run.py (twice: the slots without a real bus are read from the last run's schedule.json)."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
ALL = {s for tr in T.values() for t in tr for s in t['S']}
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
    if ' + ' in name: why += ' Through bus: linked in the IDS JMK vehicle blocks of 28 Sep 2026; the same trips run on 15 Dec 2026.'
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
 'Hustopeče – Velké Němčice – Židlochovice – Hrušovany u Brna. The real buses run to Hrušovany, railway station, in the early afternoon (Hustopeče '
 '13:51, 14:21, 14:51 and 15:21, Hrušovany 12:35, 14:35, 15:05, 15:35 and 16:05), then once an hour to Židlochovice, railway station (Hustopeče 16:21 to'
 ' 19:21, Židlochovice 16:55 to 18:55, also 13:55). The 15:41 from Hustopeče ends at Velké Němčice. The 13:35 from Hrušovany runs on at Velké Němčice as'
 ' 522 (521 + 522). Simplified: Hrušovany every 90 and Židlochovice every 60, one bus each; before 22 Dec these trips were cut into four lines every 480'
 ' of one bus each.',
 sim('521', 90, 'Every 90: Hustopeče 12:21, 13:51, 15:21, 16:51, 18:21 and 19:51 – Hrušovany u Brna, railway station, 30 minutes; Hrušovany 13:05, 14:35, 16:05, 17:35 '
     'and 19:05 back, 31 minutes. One bus.',
     leg(HU, HR, '13:51', core_to='Velké Němčice, Brněnská', notvia=[ZZ], skip=['12:51'], sp=102), leg(HR, HU, '14:35')),
 sim('521 Židlochovice', 60, 'Every 60: Hustopeče :21 – Velké Němčice – Nosislav – Židlochovice, railway station, 27 minutes; Židlochovice :53 back, 26 minutes (the real buses '
     'leave at :55). One bus.',
     leg(HU, ZZ, 21), leg(ZZ, HU, 53)),
 sim('521 + 522', 480, 'One bus: Hustopeče 12:51 as 521 to Hrušovany (30 minutes), back at 13:35 as 521 to Velké Němčice, škola, on at 13:55 as 522 through Křepice, '
     'Nikolčice and Kurdějov to Hustopeče (14:24).',
     leg(HU, HR, '12:51'), leg(HR, VNS, '13:35', sp=25), leg8('522', VNS, HU, sp=53, note='the bus runs on as 522'), window=['12:30', '15:00']))

CUR = '522'
line(CUR, [ZZ, 'Velké Němčice, Boudky', 'Šitbořice, Nikolčická', 'Diváky, obecní úřad', HU],
 'Židlochovice, railway station – Nosislav – Velké Němčice – Křepice – Nikolčice – Šitbořice – Diváky – Kurdějov – Hustopeče, about hourly: Židlochovice'
 ' 12:10, 13:10, then :25 from 14:25 to 19:25, Hustopeče 12:53, 13:38, 14:08, 14:38, 15:38, 16:12, 17:12, 18:27 and 19:59. Short trips Židlochovice '
 '14:55 and 15:55 to Šitbořice, back 15:34: a line of their own. The 13:55 from Velké Němčice is the 521 bus running on (card 521). Simplified: every 60'
 ' and every 120; before 22 Dec 522 was typed every 480 with seven departures each way and the short trips were left off.',
 sim('522', 60, 'Every 60: Židlochovice, railway station :25 – Hustopeče, 53 minutes; Hustopeče :28 back, 54 minutes. Two buses.',
     leg(ZZ, HU, 25, sp=27), leg(HU, ZZ, 28, sp=26)),
 sim('522 Šitbořice', 120, 'Every 120: Židlochovice, railway station :55 in even hours – Velké Němčice – Šitbořice, Nikolčická, 27 minutes; Šitbořice :34 in odd hours back, 28 '
     'minutes. One bus.',
     leg(ZZ, 'Šitbořice, Nikolčická', '14:55', notvia=[HU], sp=31), leg('Šitbořice, Nikolčická', ZZ, '15:34', notvia=[HU], sp=32)))

CUR = '531'; PZ = 'Pouzdřany, obecní úřad'
line(CUR, [HU, 'Popice', PZ],
 'Hustopeče – Popice – Pouzdřany, one bus, typed as it runs: Hustopeče 12:50, 14:10, 16:10 and 17:15, Pouzdřany 13:10, 14:30 and 16:30. The last way back, Pouzdřany 17:35, has no real '
 'bus. The trip Šakvice – Popice and back (14:06, 14:16) is not typed; its stops are on this line and on 543.',
 sim('531', 480, 'Hustopeče – Pouzdřany, 18 minutes; back 19 minutes. The bus turns at Pouzdřany in 2 minutes, as in the timetable.',
     leg(HU, PZ, ['12:50', '14:10', '16:10', '17:15']), leg(PZ, HU, ['13:10', '14:30', '16:30', '17:35'], lay=2), window=['12:30', '18:00']))

CUR = '543'; SO, SZ = 'Šakvice, obecní úřad', 'Šakvice, železniční stanice'
line(CUR, [SO, 'Šakvice, železniční stanice', HU],
 'Šakvice – Hustopeče, hourly: Hustopeče :50, Šakvice :51, two buses. The bus that leaves Šakvice at 14:51 runs on at Hustopeče as 542 to Velké Pavlovice (15:13) and comes '
 'back as 542 (15:30); that hour is the Simutrans line 543 + 542, so 543 has the other seven each way. The short trip Šakvice – railway station 14:30 (back 14:38) is on 543 + 542 too, whose bus waits at Šakvice then.',
 sim('543', 480, 'Šakvice – Hustopeče, 15 minutes; back 16 to 24 minutes. Seven departures from each end, without the hour of 543 + 542; the 19:43 and the 19:51 really end at the Šakvice railway station. Two buses.',
     leg(HU, SO, ['12:50', '14:50', '15:50', '16:50', '17:50', '18:50', '19:43'], window=['14:30', '18:00']),
     leg(SO, HU, ['12:51', '13:51', '15:51', '16:51', '17:51', '18:51', '19:51'], window=['15:00', '18:30'])),
 sim('543 + 542', 480, 'One bus: Hustopeče 13:50 to Šakvice as 543, 14:30 to the Šakvice railway station and 14:38 back, 14:51 back to Hustopeče, on at 15:13 as 542 to Velké Pavlovice, 15:30 back to Hustopeče as 542. '
     'It changes number at Hustopeče and waits there 6 minutes.',
     leg(HU, SO, '13:50'), leg(SO, SZ, '14:30', sp=71), leg(SZ, SO, '14:38', sp=74, lay=2), leg(SO, HU, '14:51'), leg8('542', HU, VP, '15:13', sp=46, notvia=[BA], note='the bus runs on as 542'), leg8('542', VP, HU, '15:30', sp=49, notvia=[BA]), window=['13:30', '16:00']))

CUR = '542'; VB = 'Velké Bílovice, autobusové nádraží'
line(CUR, [BA, VB, VP, HU],
 'Břeclav – Moravský Žižkov – Velké Bílovice – Velké Pavlovice – Hustopeče. The real buses leave Břeclav at :14 every hour (14:24 instead of 14:14) and also at 13:44 (to Velké Bílovice, back 14:11), 14:44 and 15:44 (to Velké Pavlovice), Hustopeče at :53 (12:43 instead of 12:53) and also at 14:23. '
 'Two of them run on beyond the bus station: Hustopeče 12:43 to Gumotex and the Břeclav 14:24 from Gumotex (14:16); Gumotex, BORS and Pohansko are on the town lines. Simplified: every 45, three buses. Short trips Hustopeče – Velké Pavlovice (Hustopeče 13:13 and 16:13, back '
 '13:30 and 16:30) are their own line; the 15:13 and 15:30 are the 543 bus (card 543), the 14:30 from Velké Pavlovice is on the road of 542.',
 sim('542', 45, 'Every 45: Břeclav 12:14, 12:59, 13:44, 14:29 and so on – Hustopeče, 56 minutes; Hustopeče 12:38, 13:23, 14:08, 14:53 and so on back, 53 minutes. Three buses.',
     leg(BA, HU, '12:14', sp=73), leg(HU, BA, '14:53', sp=74)),
 sim('542 Velké Pavlovice', 480, 'Hustopeče – Velké Pavlovice, 15 minutes each way, as the real 13:13 / 13:30 and 16:13 / 16:30. One bus; it turns at Velké Pavlovice in 2 minutes.',
     leg(HU, VP, ['13:13', '16:13'], notvia=[BA], skip=['15:13'], sp=26), leg(VP, HU, ['13:30', '16:30'], notvia=[BA], skip=['15:30'], lay=2, sp=27), window=['13:00', '17:00']))

CUR = '540'; DDJ = 'Dolní Dunajovice, Jednota'
line(CUR, [MI, 'Dolní Dunajovice, rozcestí', 'Dolní Věstonice', 'Strachotín', HU],
 'Mikulov – Dolní Dunajovice – Perná – Dolní Věstonice – Strachotín – Hustopeče, hourly: Hustopeče :01, Mikulov :12 (from 14:12). Off the pattern: Mikulov 12:07, 13:27 '
 'and 14:27 (peak extras), Hustopeče 14:31. Some trips go round by Dolní Dunajovice, Jednota; the line takes it towards Mikulov, as the 16:01 and the 18:01 do.',
 sim('540', 60, 'Every 60: Hustopeče :01 – Dolní Dunajovice, Jednota – Mikulov, 52 minutes; Mikulov :12 back by the straight road, 46 minutes. Two buses.',
     leg(HU, MI, 1, sp=34), leg(MI, HU, 12, sp=113)),
 sim('540 Jednota', 120, 'Every 120: Hustopeče :31 in even hours – Dolní Dunajovice, Jednota – Mikulov, 52 minutes; Mikulov :27 in odd hours back the same way, 51 minutes. One bus.',
     leg(HU, MI, '14:31', sp=26), leg(MI, HU, '13:27', sp=19)))

CUR = '541'; VH = 'Velké Hostěrádky, obecní úřad'
line(CUR, [HU, 'Boleradice', KL, VH],
 'Hustopeče – Horní Bojanovice – Boleradice – Klobouky u Brna – Krumvíř – Velké Hostěrádky, hourly: Hustopeče :27 (12:27 to 16:27 and 18:27), Velké '
 'Hostěrádky :40 (12:40 to 17:40). The short trips Hustopeče 13:57 to Boleradice, 14:57 and 17:27 to Klobouky and Klobouky 15:33 back are on the road of'
 ' the line. Simplified: every 60; before 22 Dec it was typed every 480 with five departures each way.',
 sim('541', 60, 'Every 60: Hustopeče :27 – Velké Hostěrádky, 57 minutes; Velké Hostěrádky :33 back, 52 minutes (the real buses leave at :40; at :33 two buses are '
     'enough). Two buses.',
     leg(HU, VH, 27, sp=11), leg(VH, HU, 33, sp=14)))

CUR = '550'; ZR = 'Zaječí, restaurace'
line(CUR, [VP, ZR, 'Rakvice, kostel', MIL, MI],
 'Velké Pavlovice – Zaječí – Rakvice – Přítluky, Nové Mlýny – Milovice (– Mikulov), hourly: Velké Pavlovice :04, Milovice :22. Two buses go on to Mikulov by the straight road '
 '(Velké Pavlovice 12:04 and Hustopeče 14:03) and two come from there (13:08 and 14:55): a line of its own, 550 Mikulov, which also calls at Zaječí, škola, as the real 12:04, 13:04 and 14:03 do. The 14:25 from Mikulov '
 'runs on at Milovice as 570, then as 555 and 159 (card 570: 550 + 570 + 555 + 159). The short trips to Rakvice (14:01, 18:04, back 14:23) are on the road of the line.',
 sim('550', 60, 'Velké Pavlovice – Milovice, 32 minutes; back round Rakvice, 33 minutes.', leg(VP, MIL, 4, notvia=[MI]), leg(MIL, VP, 22)),
 sim('550 Mikulov', 120, 'Every 120: Hustopeče :03 in even hours – Starovičky – Zaječí, škola – Nové Mlýny – Milovice – Mikulov, 51 minutes; Mikulov :56 in even hours (the real 14:55, which waits 10 minutes at Milovice) – Milovice – '
     'Rakvice – Zaječí – Velké Pavlovice, 50 minutes, then without passengers to Hustopeče. One bus.',
     leg(HU, MI, '14:03', sp=52), leg(MI, VP, '14:56', sp=23, rt=50), empty(VP, HU, 13)), anchor='16:00')

CUR = '551'; VPH = 'Velké Pavlovice, Hodonínská'
line(CUR, [VP, 'Bořetice', KO, 'Brumovice, železniční stanice', KL],
 'Velké Pavlovice – Němčičky – Bořetice – Vrbice – Kobylí – Brumovice – Klobouky u Brna, hourly: Velké Pavlovice :08, Klobouky :05. Through buses: Klobouky 15:35 and '
 '16:35 to Kobylí are the 109 buses from Brno (card 109: 109 + 551); Kobylí 13:48 to Velké Pavlovice and 13:58 back are a 662 bus from Kyjov (card 662: 662 + 551). '
 'The 12:30 Velké Pavlovice – Kobylí is not typed. In school time eight more buses of 542, 550 and 551 call at Velké Pavlovice, gymnázium, two minutes from the bus station; here only 662 + 551 does.',
 sim('551', 60, 'Velké Pavlovice – Klobouky u Brna, 48 minutes; back 49 minutes.', leg(VP, KL, 8), leg(KL, VP, 5)))

# ------------------------------------------------------------------------------------------------ Břeclav, Lednice, Valtice, Mikulov
CUR = '570'
line(CUR, [MI, 'Dolní Věstonice', MIL, LE, BA],
 'Mikulov – Klentnice – Perná – Horní and Dolní Věstonice – Pavlov – Milovice – Bulhary – Lednice – Břeclav, hourly: Břeclav :07 to :10, Mikulov :33, three buses. '
 'Through buses at Lednice: Břeclav 12:40 on as 555 to Hlohovec and back 13:48 as 555, on at 14:00 as 570 to Břeclav (570 + 555 Hlohovec); Gumotex 14:30 on as 555 to Valtice '
 '(570 + 555 Valtice); Milovice 14:41 to Lednice, the 550 bus from Mikulov, on as 555 and 159 (550 + 570 + 555 + 159). Gumotex 14:20 to Dolní Věstonice '
 'and its 15:25 back are a line of their own, 570 Dolní Věstonice; it also stands for the Břeclav 14:47 (by Pavlov, R. Gajdoše) and for the three buses that call at Lednice, Nejdek on the way to '
 'Břeclav (13:14, 14:24, 15:54). Not on their minute: Mikulov 12:23 (to Gumotex) and Lednice 15:00 to Břeclav; the Břeclav 18:10 ends at Milovice.',
 sim('570', 60, 'Břeclav – Mikulov through Lednice, Nejdek, 79 minutes; back 75 minutes.', leg(BA, MI, 7, stops_via=['Lednice, Nejdek']), leg(MI, BA, 33)),
 sim('570 Dolní Věstonice', 120, 'Every 120: Gumotex :20 in even hours – Břeclav – Lednice, Nejdek – Pavlov – Dolní Věstonice, 58 minutes; Dolní Věstonice :25 in odd hours back the same way to Gumotex, '
     '52 minutes. One bus.',
     leg(GU, 'Dolní Věstonice', '14:20', sp=86), leg('Dolní Věstonice', GU, '15:25', core_to=BA, sp=29)),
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
 'Mikulov – Sedlec – Valtice, about hourly: Mikulov :10 (12:10 to 17:10, 13:12), Valtice 13:11, 14:11, 15:17, 16:03, 16:50 and 18:18. In Mikulov the '
 'buses go round the town, some by G-centrum and the supermarket, some by Hliniště and Gagarinova; the rows take both. Mikulov 12:49 runs on at Valtice '
 'as 571 to Břeclav: on its own Simutrans line, 585 + 571. Mikulov 18:10 to Žižkova and back is on the road of the line. Simplified: two lines every 120,'
 ' together every hour. They differ only on the way back: 585 by Hliniště and Gagarinova (as the 13:11, 15:17, 16:50 and 18:18), 585 Pod Kozím hrádkem by that stop (as the 14:11, 16:03 and 18:21).',
 sim('585', 120, 'Every 120: Mikulov :10 in even hours – G-centrum – Sedlec – Valtice, 42 minutes; Valtice :11 in odd hours back by Hliniště, 35 minutes. One bus.',
     leg(MI, VA, '12:10', skip=['12:49'], sp=20), leg(VA, MI, '13:11', sp=17)),
 sim('585 Pod Kozím hrádkem', 120, 'Every 120: Mikulov :10 in odd hours – G-centrum – Sedlec – Valtice, 42 minutes; Valtice :11 in even hours back by Pod Kozím hrádkem, 36 minutes. One bus.',
     leg(MI, VA, '13:10', skip=['12:49'], sp=20), leg(VA, MI, '14:11', sp=19)),
 sim('585 + 571', 480, 'One bus: Mikulov 12:49 as 585 to Valtice (13:12), on at 13:16 as 571 to Břeclav (13:36). The timetable does not say how it gets back; here it goes '
     'back to Mikulov without passengers.',
     leg(MI, VA, '12:49', sp=18), leg8('571', VA, BA, '13:16', sp=16, note='the bus runs on as 571'), empty(BA, MI, 45), window=['12:30', '14:30']))

CUR = '574'; LS, RK = 'Ladná, škola', 'Rakvice, kostel'
line(CUR, [BA, 'Ladná, železniční stanice', LS, PO, RK],
 'Břeclav – Stará Břeclav – Ladná, about once an hour: Břeclav 12:55, 14:05, then :10 from 15:10 to 18:10, Ladná 13:15, 14:28, then :35 from 15:35 to '
 '18:35 (the 13:15 really goes on to Gumotex). One bus goes from Gumotex by Ladná and Podivín to Rakvice at 14:20 and comes back at 15:03; Podivín, '
 'mech. stř. and Rakvice, U Šutráku have no other bus. At 12:47 a bus runs only Podivín – Rakvice, back at 12:55; here it is a whole round of 574 '
 'Rakvice, from Gumotex 12:12. Simplified: Ladná every 60, one bus, and the Rakvice rounds a line of their own; before 22 Dec the Rakvice bus also ran '
 'the later Ladná trips, one line every 480 with 9 rows.',
 sim('574', 60, 'Every 60: Břeclav :10 – Stará Břeclav – Ladná, škola, 21 minutes; Ladná :35 back, 20 minutes. One bus.',
     leg(BA, LS, 10, stops_via=['Břeclav, poliklinika'], skip=['14:25'], rt=21), leg(LS, BA, 35, stops_via=['Břeclav, poliklinika'], skip=['15:20'], rt=20)),
 sim('574 Rakvice', 480, 'Gumotex – Břeclav – Ladná – Podivín – Rakvice, 42 minutes; back to Břeclav 33 minutes, then without passengers to Gumotex. Gumotex 12:12 and 14:20, '
     'Rakvice 12:56 and 15:04: a minute after the real 12:55 and 15:03, so that the bus has 2 minutes to turn. The first round is really only Podivín 12:47 '
     '– Rakvice and back. One bus.',
     leg(GU, RK, knot=PO, knot_at=['12:47', '14:55'], knot_rt=35, sp=43), leg(RK, BA, ['12:56', '15:04'], core_to=PO, sp=48), empty(BA, GU, 5), window=['12:00', '16:00']))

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
     leg(MI, HN, ['13:07', '14:12', '15:07', '17:17', '18:07'], core_to='Drnholec'),
     leg(HN, MI, knot='Hrušovany nad Jevišovkou, Lidická VÚPP', knot_at=['12:53', '14:03', '15:08', '16:03', '18:13'], knot_rt=2), window=['12:30', '18:30']),
 sim('174 19:45', 480, 'Drnholec 19:45 to Nový Přerov, 11 minutes; the real bus comes from Vranovice as 530 (Brno-venkov sheet), in the game it runs back to Drnholec empty. One bus.',
     leg('Drnholec', 'Nový Přerov', '19:45', sp=102), empty('Nový Přerov', 'Drnholec', 11), window=['19:30', '20:20']))

CUR = '556'; DBD = 'Dolní Bojanovice, dolní zastávka'
line(CUR, [HO, DBD, 'Lužice, u školy', PR, 'Moravský Žižkov, křižovatka', 'Velké Bílovice, autobusové nádraží', PO],
 'Hodonín – Dolní Bojanovice or Lužice – Josefov – Prušánky – Moravský Žižkov – Velké Bílovice – Podivín, hourly: Hodonín :56, Podivín :15, by Dolní '
 'Bojanovice. Eight of the real trips go by Lužice (Hodonín 14:26, 15:26, 16:56, 18:56 and 19:56, Podivín 12:45, 14:45 and 18:15): they have a line of '
 'their own since 22 Dec, 556 Lužice every 120. The short trips Podivín – Moravský Žižkov (12:15, back 12:55) are on the road of both. At Hodonín 16:56 and 18:56 and Podivín 18:15 there is no real bus by Dolní Bojanovice.',
 sim('556', 60, 'Hodonín – Podivín, 46 minutes; back 48 minutes, both through Dolní Bojanovice and Písečný.', leg(HO, PO, 56, via=[DBD]), leg(PO, HO, 15, via=[DBD])),
 sim('556 Lužice', 120, 'Every 120: Hodonín :26 in odd hours – Lužice – Josefov – Podivín, 46 minutes; Podivín :37 in even hours back, 47 minutes. One bus.',
     leg(HO, PO, '15:26', via=['Lužice, u školy'], sp=51), leg(PO, HO, '14:37', via=['Lužice, u školy'], sp=50)))

# ------------------------------------------------------------------------------------------------ Brno – Klobouky – Čejč – Hodonín
CUR = '109'
line(CUR, [BR, 'Telnice', 'Borkovany', KL, CE, 'Mutěnice, škola', HO],
 'Brno – Telnice – Klobouky u Brna – Čejč – Mutěnice – Hodonín. Hourly Brno :14 – Hodonín :17 through. Hourly Brno :44 – Čejč :10 (real buses Brno 12:44'
 ' to 16:44, Čejč 14:00, 15:10, 16:10 and 17:10; the 17:44 and 18:44 from Brno really run on to Hodonín, here they end at Čejč). Hourly Brno :04 – Klobouky :13 (real buses at uneven minutes, Brno 13:59 to 17:34, Klobouky 12:29 to 16:19). Hodonín – Čejč short trips: Hodonín 12:47, 14:47, 15:47 and'
 ' 16:47, back 15:51 and 16:51, a line of their own (109 Hodonín). Through buses: Brno 14:34 and 15:39 run on at Klobouky as 551 to '
 'Kobylí (109 + 551); the Čejč 15:01 to Hodonín is the 655 bus from Ždánice (655 + 109). Off the pattern: Hodonín 13:37 to Mutěnice and 13:47 to Brno. '
 'The rows from Hodonín and of 109 Klobouky go by Borkovany, the others take the straight road. Simplified: 109 Čejč, 109 Klobouky and 109 Hodonín run every 60; before 22 Dec Čejč and Klobouky were typed every 480 with four and five departures each way, and of the Hodonín – Čejč trips only the 15:47 and its 16:51 back, on 655 + 109.',
 sim('109', 60, 'Brno – Hodonín, 90 minutes; back 91 minutes.', leg(BR, HO, 14), leg(HO, BR, 17)),
 sim('109 Čejč', 60, 'Every 60: Brno :44 – Klobouky u Brna – Čejč, 67 minutes; Čejč :10 back, 65 minutes. Three buses.',
     leg(BR, CE, 44, notvia=[HO], sp=29), leg(CE, BR, 10, notvia=[HO], sp=44)),
 sim('109 Klobouky', 60, 'Every 60: Brno :04 – Borkovany – Klobouky u Brna, 49 minutes; Klobouky :13 back, 49 minutes. Two buses.',
     leg(BR, KL, 4, notvia=[CE], skip=['14:34', '15:39'], sp=167), leg(KL, BR, 13, notvia=[CE], sp=172)),
 sim('109 + 551', 480, 'Two buses: Brno 14:34 and 15:39 as 109 to Klobouky u Brna, on at 15:35 and 16:35 as 551 through Morkůvky and Brumovice to Kobylí. They wait at '
     'Klobouky 12 and 7 minutes. The timetable does not say how they get back; here they go back to Brno without passengers.',
     leg(BR, KL, ['14:34', '15:39'], notvia=[CE], sp=171), leg8('551', KL, KO, ['15:35', '16:35'], sp=62, note='the bus runs on as 551'), empty(KO, BR, 55), window=['14:00', '17:00']),
 sim('109 Hodonín', 60, 'Every 60: Hodonín :47 – Mutěnice – Čejč, 23 minutes; Čejč :51 back, 23 minutes. Two buses.',
     leg(HO, CE, '14:47', notvia=[BR]), leg(CE, HO, '15:51', notvia=[BR], skip=['15:01'])),
 anchor='16:00')

CUR = '106'; ZA = 'Žarošice'
line(CUR, [BR, 'Slavkov u Brna, autobusová stanice', ZA, KY],
 'Brno – Slavkov u Brna – Žarošice – Dražůvky – Kyjov, hourly: Brno :42, Kyjov :57. Brno has extra buses at :12 from 14:12 to 16:12 that do not come back to Brno '
 '(at Kyjov 7 arrive and 4 leave, 13:00-17:00): off the pattern. Through buses at Žarošice: Kyjov 15:11 as 660 on at 15:42 as 106 to Brno, and Brno 17:12 as 106 on at 18:00 '
 'as 660 to Kyjov, one bus (card 660: 660 + 106).',
 sim('106', 60, 'Brno – Kyjov, 80 minutes each way.', leg(BR, KY, 42), leg(KY, BR, 57)))

CUR = '642'; BU = 'Bučovice, autobusová stanice'
line(CUR, [KY, 'Bukovany', 'Ždánice', BU],
 'Kyjov – Bukovany – Lovčice – Ždánice – Bučovice: Kyjov 12:11, 13:06, 14:11, 15:11, 17:11 and 19:11, Bučovice 13:29, 14:17, 15:17, 16:17 and 18:17 (the'
 ' first two each way run to and from the school). Short trips Kyjov – Ždánice: Kyjov 12:41 to 15:41 at :41, 16:11 and 18:21, Ždánice 12:36, 14:21, '
 '15:11, 17:11 and 19:41. The trips Bučovice, u školy – Kloboučky (12:42, back 12:58) are on the road of the line. Simplified: Bučovice every 60 and '
 'Ždánice every 120; before 22 Dec both were typed every 480 with three departures each way.',
 sim('642', 60, 'Every 60: Kyjov :11 – Ždánice – Bučovice, 43 minutes; Bučovice :17 back, 51 minutes. Two buses.',
     leg(KY, BU, 11, sp=34), leg(BU, KY, 17, sp=39)),
 sim('642 Ždánice', 120, 'Every 120: Kyjov :41 in odd hours – Bukovany – Lovčice – Ždánice, 27 minutes; Ždánice :11 in odd hours back, 27 minutes. One bus.',
     leg(KY, 'Ždánice', '13:41', notvia=[BU]), leg('Ždánice', KY, '15:11', notvia=[BU])))

CUR = '655'; NM, ZD = 'Násedlovice, mlýn', 'Ždánice'
line(CUR, [ZD, ZA, NM, CE],
 'Ždánice – Archlebov – Žarošice – Násedlovice – Karlín – Čejč. Between Ždánice and Násedlovice about every half hour: one bus an hour goes on to Čejč '
 '(past Násedlovice at :43, from Čejč :58), the other turns at Násedlovice, mlýn (Ždánice 13:20, 14:45 and 15:45 by Dražůvky, 16:50, 17:50, 18:20 and 19:20, '
 'Násedlovice 14:16, 15:46, 16:46, 17:46 and 18:16). The 16:10 from Ždánice ends at Násedlovice and another bus goes on at 16:43 to Čejč: here it is one'
 ' trip. Through buses: Ždánice 14:15 to Čejč runs on as 109 to Hodonín (655 + 109); Násedlovice 16:46 to Žarošice runs on as 660 to Kyjov (655 + 660). '
 'The short trips Násedlovice – Žarošice (12:16, back 12:32) and Čejč – Karlín (13:43, back 13:52) are on the road of the line. Simplified: Čejč every 60 and Násedlovice every 120, which with the through buses is as many as the real ones; before 22 Dec they were typed every 480 with three and four departures each way, and the 655 + 109 bus also ran two 109 trips, Hodonín 15:47'
 ' and Čejč 16:51 (the Hodonín – Čejč trips are on card 109).',
 sim('655', 60, 'Every 60: Ždánice :15 – Násedlovice :38 – Čejč, 41 minutes; Čejč :58 back, 40 minutes. Two buses (the real buses leave Ždánice about :20; at :15 two '
     'buses are enough).',
     leg(ZD, CE, knot=NM, knot_at=['15:38'], knot_rt=23, skip=['14:20'], sp=79), leg(CE, ZD, 58)),
 sim('655 Násedlovice', 120, 'Every 120: Ždánice :45 in odd hours – Dražůvky – Žarošice, za školou – Násedlovice, mlýn, 28 minutes; Násedlovice :46 in even hours back by the straight road, 22 minutes. One bus.',
     leg(ZD, NM, '15:45', notvia=[CE], skip=['16:10'], sp=107), leg(NM, ZD, '16:46', notvia=[CE], sp=74)),
 sim('655 + 109', 480, 'One bus: Ždánice 14:15 as 655 through Dražůvky to Čejč, on at 15:01 as 109 to Hodonín (15:24). The timetable does not say how it gets back to Ždánice;'
     ' here it goes back without passengers.',
     leg(ZD, CE, '14:15', sp=107), leg8('109', CE, HO, sp=229, note='the bus runs on as 109'), empty(HO, ZD, 40), window=['14:00', '16:00']),
 sim('655 + 660', 480, 'One bus: Násedlovice 16:46 as 655 to Žarošice, on at 16:57 as 660 to Kyjov (17:23). The timetable does not say how it gets back; here it goes back '
     'to Násedlovice without passengers.',
     leg(NM, ZA, '16:46', sp=12), leg8('660', ZA, KY, sp=28, note='the bus runs on as 660'), empty(KY, NM, 25), window=['16:30', '18:00']))

CUR = '660'; DA = 'Dambořice'
line(CUR, [KY, 'Sobůlky', ZA, 'Uhřice, dolní zastávka', DA],
 'Kyjov – Sobůlky – Dražůvky – Žarošice – Uhřice – Dambořice, about hourly: Kyjov 12:06, 13:06, 14:06, 14:46, 15:56, 17:26 and 18:41, Dambořice :07 from'
 ' 13:07 to 16:07, 12:37 and 18:07. Short trips to Dražůvky (14:31, back 14:54) and Uhřice (16:51, back 17:26) are on the road of the line. Here every bus goes in to '
 'Dražůvky, as the real 14:31, 15:11 and 18:41 from Kyjov and 12:37, 14:54 and 18:00 to Kyjov do. Through '
 'buses at Žarošice: Kyjov 15:11 runs on at 15:42 as 106 to Brno, and Brno 17:12 as 106 runs on at 18:00 as 660 to Kyjov: one bus, 660 + 106. The 655 '
 'bus from Násedlovice runs on at 16:57 as 660 to Kyjov (card 655). Simplified: every 60; before 22 Dec it was typed every 480 with five departures each'
 ' way.',
 sim('660', 60, 'Every 60: Kyjov :06 – Dražůvky – Žarošice, škola – Dambořice, 48 minutes; Dambořice :07 back the same way, 48 minutes. Two buses.',
     leg(KY, DA, 6, sp=39, rt=48), leg(DA, KY, 7, sp=18)),
 sim('660 + 106', 480, 'One bus: Kyjov 15:11 as 660 through Sobůlky and Dražůvky to Žarošice, on at 15:42 as 106 to Brno (16:27); Brno 17:12 as 106 to Žarošice, on at 18:00 '
     'as 660 to Kyjov (18:28). It waits at Žarošice 3 minutes each way.',
     leg(KY, ZA, '15:11', sp=143), leg8('106', ZA, BR, '15:42', sp=22, note='the bus runs on as 106'), leg8('106', BR, ZA, '17:12', sp=23), leg(ZA, KY, '18:00', sp=142, note='the bus runs on as 660'),
     window=['15:00', '18:30']))

CUR = '661'
line(CUR, [KY, 'Želetice', 'Násedlovice'],
 'Kyjov – Strážovice – Stavěšice – Nenkovice – Želetice – Násedlovice, typed as it runs: Kyjov 14:27, 15:27 and 18:27, Násedlovice 13:01. No other line has the road Želetice – Násedlovice. The '
 'two buses of the 14:27 and 15:27 come back at 15:01 and 16:01, when no 661 runs (from Nenkovice on, 106 does).',
 sim('661', 480, 'Kyjov – Násedlovice, 30 minutes; back 31 minutes. Two buses.',
     leg(KY, 'Násedlovice', ['14:27', '15:27', '18:27'], sp=101), leg('Násedlovice', KY, ['13:01', '15:01', '16:01'], sp=102), window=['13:00', '18:30']))

CUR = '662'; SM = 'Svatobořice-Mistřín, Mistřín'
line(CUR, [KY, SM, 'Šardice', CE, 'Brumovice, železniční stanice', KO],
 'Kyjov – Svatobořice-Mistřín – Šardice – Hovorany – Čejč – Terezín – Brumovice – Kobylí. To Kobylí Kyjov 14:39, 15:39 and 17:39, back 12:39, 13:39, '
 '15:39, 16:39 and 18:39; other buses turn at Čejč (Kyjov 12:21, 13:39, 14:09, 15:09, 16:09, 16:39 and 18:39, Čejč 14:51, 15:21 and 17:51). Through '
 'buses at Kobylí: Kyjov 13:04 on as 551 to Velké Pavlovice, back 13:58 as 551 and on at Kobylí as 662 to Kyjov (14:50): 662 + 551. The short trips Čejč'
 ' – Kobylí (14:10, back 14:39), Čejč – Šardice (16:21, back 16:37) and Čejč 17:21 to Mistřín are on the road of the line. Simplified: Kobylí every 60 '
 'and Čejč every 120; before 22 Dec both were typed every 480 with three departures each way.',
 sim('662 Kobylí', 60, 'Every 60: Kyjov :39 – Čejč – Kobylí, 42 minutes; Kobylí :39 back, 41 minutes. Two buses.',
     leg(KY, KO, 39, skip=['13:04'], sp=31), leg(KO, KY, 39, skip=['14:09'], sp=34)),
 sim('662 Čejč', 120, 'Every 120: Kyjov :09 in even hours – Šardice – Hovorany – Čejč, 28 minutes; Čejč :21 in odd hours back, 29 minutes. One bus.',
     leg(KY, CE, '14:09', notvia=[KO], sp=29), leg(CE, KY, '15:21', notvia=[KO], sp=32)),
 sim('662 + 551', 480, 'One bus: Kyjov 13:04 as 662 to Kobylí, on as 551 to Velké Pavlovice (13:57), back at 13:58 as 551 and on at Kobylí as 662 to Kyjov (14:50).',
     leg(KY, KO, '13:04', sp=25), leg8('551', KO, VP, sp=136, note='the bus runs on as 551'), leg8('551', VP, KO, '13:58', sp=135, lay=1),
     leg(KO, KY, sp=28, note='the bus runs on as 662'), window=['12:30', '15:00']))

CUR = '663'; DK = 'Dubňany, kostel'
line(CUR, [HO, 'Dubňany, škola', 'Svatobořice-Mistřín, Mistřín', KY, DK],
 'Hodonín – Dubňany – Milotice, rozcestí – Svatobořice-Mistřín – Kyjov about every half hour (Hodonín :17 and :47, Kyjov :10 and :40), every quarter '
 'hour from 13:25 to 14:32. Short trips Hodonín – Dubňany, kostel about every half hour (Hodonín :12 and :42, Dubňany :08 and :38). The 15:32 and 16:47 '
 'run on to the Kyjov railway station and the 18:13 starts there (the station is on 666). The 12:12, 13:02 and 13:52 to Dubňany go round by the učiliště'
 ' and Jarohněvice (on 159). The 12:12, 13:02 and 14:42 call at Horní Huť; here every bus of 663 Dubňany does, on the way out. Simplified: both every 30; before 22 Dec they were typed every 480 with eight departures each way.',
 sim('663', 30, 'Every 30: Hodonín :17 and :47 – Dubňany – Svatobořice-Mistřín – Kyjov, 33 minutes; Kyjov :10 and :40 back, 33 minutes. Three buses.',
     leg(HO, KY, 17, sp=29), leg(KY, HO, 10, sp=40)),
 sim('663 Dubňany', 30, 'Every 30: Hodonín :12 and :42 – Dubňany, Horní Huť – kostel, 25 minutes; Dubňany :08 and :38 back, 20 minutes. Two buses; at Dubňany the bus turns in 1 minute, as the real 14:42 does.',
     leg(HO, DK, 12, notvia=[KY], sp=183), leg(DK, HO, 8, notvia=[KY], sp=184)))

CUR = '664'; TO = 'Ratíškovice, rozcestí Tomáš'
line(CUR, [HO, 'Ratíškovice', 'Vacenovice', 'Milotice, škola', KY],
 'Hodonín – Ratíškovice – Vacenovice – Milotice – Vlkoš – Kyjov, about every half hour. By the main road 12 buses leave Hodonín and 11 leave Kyjov '
 'between 12:00 and 20:00, at uneven minutes. Three more each way go by Ratíškovice, rozcestí Tomáš, Milotice, drůbežárna and the Kyjov airfield and '
 'glassworks, which have no other bus: a line of their own, as they run. Simplified: the main road runs every 30 at the minutes the real buses keep most'
 ' often, Hodonín :15 and :45, Kyjov :24 and :54; between 12:00 and 20:00 no real bus is more than 10 minutes from a slot. Before 22 Dec 664 was four lines every 480, three of '
 'them one bus on both roads.',
 sim('664', 30, 'Every 30: Hodonín :15 and :45 – Vacenovice – Milotice – Kyjov, 45 minutes; Kyjov :24 and :54 back, 45 minutes. Four buses.', leg(HO, KY, 15, notvia=[TO]), leg(KY, HO, 24, notvia=[TO])),
 sim('664 Tomáš', 480, 'Hodonín – rozcestí Tomáš – Milotice, drůbežárna – airfield – Kyjov, 38 minutes each way. Three each way as they run: Hodonín 14:10, 14:35 and 15:05, '
     'Kyjov 14:26, 14:56 and 16:51. Three buses; the 14:26 from Kyjov leaves Hodonín again a minute after it arrives, as in the timetable.',
     leg(HO, KY, ['14:10', '14:35', '15:05'], via=[TO]), leg(KY, HO, ['14:26', '14:56', '16:51'], via=[TO]), window=['14:00', '17:30']))

CUR = '665'; SA = 'Strážnice, autobusová stanice'
line(CUR, [KY, 'Vracov, obecní úřad', 'Bzenec, náměstí', SA],
 'Kyjov – Vracov – Bzenec – Strážnice, hourly: Kyjov 12:40, 13:30, 14:40, 15:40 and 17:40, Strážnice :45 from 12:45 to 16:45. Short trips Kyjov – Bzenec'
 ' (13:50, 14:10, 18:50, back 14:21, 14:39) and Strážnice – Bzenec, railway station (12:10, 13:10, back 12:30, 13:30) are on the road of the line; the '
 'railway station itself is on 912 and 934. Simplified: every 60; before 22 Dec it was typed every 480 with five departures each way.',
 sim('665', 60, 'Every 60: Kyjov :40 – Vracov – Bzenec – Strážnice, 38 minutes; Strážnice :45 back, 35 minutes. Two buses.',
     leg(KY, SA, 40, sp=103), leg(SA, KY, 45, sp=16)))

CUR = '666'; OS = 'Osvětimany'
line(CUR, [KY, 'Vlkoš', 'Kelčany, ZSP', 'Žeravice, obecní úřad', 'Skalka', OS],
 'Kyjov – Kelčany – Ježov – Skalka – Vřesovice – Osvětimany, about hourly at uneven minutes: Kyjov railway station 12:42 to 15:42 at :42 (bus station '
 ':53), bus station 13:23, 17:23 and 18:33, Osvětimany 12:49, 13:35, 14:07, 15:23, 16:23, 17:09, 18:04 and 19:14. Short trips turn at Žeravice (bus '
 'station 14:53 and 16:53, back 13:01 and 15:17) or Ježov (14:23). The buses go straight by the Brandlova estate or round by Vlkoš: here 666 goes out straight and comes back by Vlkoš, and 666 Žeravice the other way round, half an hour apart at the bus station both ways. Five of the real buses each way call at Žeravice, three of them on the way to or from Osvětimany; here all do. The list of real departures from the railway station below is read at the bus station (:53) and moved 11 minutes earlier. Simplified: both every 60; before 22 Dec one line by Žeravice was typed every 480 with seven departures each way.',
 sim('666', 60, 'Every 60: Kyjov, railway station :42 – bus station :53 – Ježov – Žeravice – Skalka – Osvětimany, 46 minutes; Osvětimany :48 back by Žeravice and Vlkoš, 52 minutes. Two buses.',
     leg('Kyjov, železniční stanice', OS, knot=KY, knot_at=['14:53'], knot_rt=11, sp=33), leg(OS, 'Kyjov, železniční stanice', 48, core_to=KY, sp=36)),
 sim('666 Žeravice', 60, 'Every 60: Kyjov, bus station :23 – Vlkoš – Kelčany – Ježov – Žeravice, 23 minutes; Žeravice :48 back by the straight road, 18 minutes. One bus.',
     leg(KY, 'Žeravice, obecní úřad', 23, notvia=[OS], sp=121), leg('Žeravice, obecní úřad', KY, 48, notvia=[OS], sp=34)))

CUR = '667'
line(CUR, [KY, 'Moravany', 'Hýsly'],
 'A loop of 27 minutes from Kyjov, run both ways round: by Kostelec, Moravany, Hýsly and Kelčany at 12:59, 13:59, 14:24, 17:14 and 18:34, and the other way, Kelčany first, at 15:09 and 16:09 (667 zpět). '
 'The 14:42 from Ježov, škola joins the loop at Hýsly and also runs by Moravany and Kostelec: here it is a whole loop of 667 zpět.',
 sim('667', 480, 'Kyjov – Kostelec – Moravany – Hýsly – Kelčany – Kyjov, 27 minutes, five times as it runs. Two buses: the 13:59 is back after the 14:24 leaves.',
     leg(KY, KY, ['12:59', '13:59', '14:24', '17:14', '18:34'], only=['12:59', '13:59', '14:24', '17:14', '18:34'], sp=65), window=['12:30', '19:00']),
 sim('667 zpět', 480, 'The other way round: Kyjov – Kelčany – Hýsly – Moravany – Kostelec – Kyjov, 27 minutes, at 15:09 and 16:09 as it runs and at 14:39, which is at Hýsly at 14:48, the minute of the bus from Ježov. One bus.',
     leg(KY, KY, ['14:39', '15:09', '16:09'], only=['14:39', '15:09', '16:09'], sp=74), window=['14:30', '16:30']))

CUR = '668'; CL = 'Čeložnice'
line(CUR, [KY, 'Kostelec, točna', CL],
 'Kyjov – Kostelec – Čeložnice, hourly by one bus: Kyjov :53 (13:55), Čeložnice :23 from 15:23. Off the pattern: 13:08, 14:08, 18:33, and 17:13, 10 minutes before its slot.',
 sim('668', 60, 'Kyjov – Čeložnice, 13 to 14 minutes. One bus.', leg(KY, CL, 53), leg(CL, KY, 23)), anchor='16:00')

# ------------------------------------------------------------------------------------------------ Kyjov town lines (671, 672, 673)
CUR = '672'; NE, BS, LA, TR, BH = 'Kyjov, nemocnice', 'Kyjov, Bohuslavice, železniční stanice', 'Kyjov, Langobardská', 'Kyjov, Traktorka', 'Kyjov, Boršov, horní zastávka'
CS, KZN = 'Kyjov, ČSAD', path(354, '673')[-3]            # Nemocnice, křižovatka
IN = [KZN, LA, NE]                                      # the way in to the hospital by Langobardská, the road of the real 673/354 (nadjezd 8:58, 8:59, 9:00, 9:02)
assert 'křižovatka' in KZN and path(354, '673')[-2:] == [LA, NE], path(354, '673')[-4:]
line(CUR, [NE, KY, BS, LA, BH],
 'Kyjov town line 672: hospital – bus station – gymnázium – Boršov – Bohuslavice, railway station. The real buses run in the early afternoon: hospital '
 '13:35 and 14:35, Boršov 13:10, Bohuslavice 14:05 and 15:05, and ČSAD 14:33 to the bus station. The real 15:05 ends at Langobardská; here every bus '
 'back calls there and goes on to the hospital. Simplified: every 60 at the minutes of these trips, one bus; before 22 Dec 671, 672 and 673 were typed together as two buses that changed number, 7 and 5 rows.',
 sim('672', 60, 'Every 60: hospital :35 – bus station – Boršov – Bohuslavice, railway station, 18 minutes; Bohuslavice :05 back by Langobardská to the hospital, 20 '
     'minutes. One bus.',
     leg(NE, BS, 35, sp=248), leg(BS, NE, knot=BH, knot_at=['14:10'], knot_rt=5, core_to=KY, stops=path(227)[:-1] + IN, rt=20)))
CUR = '671'
line(CUR, [NE, KY, BH, BS],
 'Kyjov town line 671: hospital – Langobardská – bus station – Újezd – Boršov – Bohuslavice, railway station. The real buses go out four times in the '
 'afternoon (hospital 12:50 and 18:18, Traktorka 15:20, Langobardská 16:20) and come back once (Boršov 12:35); some of them end at Boršov or ČSAD. Here '
 'every bus runs the whole road by Langobardská, as the real 10:16 does. The 15:20 really starts at Traktorka, which 671 does not serve here (it is on '
 '673). Simplified: every 120, one bus; before 22 Dec the 15:20 and 16:20 were typed on the card of 672, on buses that changed number, and the others '
 'were left off.',
 sim('671', 120, 'Every 120: hospital :18 in even hours – Langobardská – bus station – Boršov – Bohuslavice, railway station, 26 minutes; Bohuslavice :47 in even hours '
     'back, 24 minutes. One bus.',
     leg(NE, BS, knot=KY, knot_at=['16:23'], knot_rt=5, core_to=CS, sp=138),
     leg(BS, NE, knot=BH, knot_at=['12:52'], knot_rt=5, core_to=KY, stops=path(101)[:3] + path(137), rt=24)))
CUR = '673'; SI = 'Kyjov, smuteční síň'
line(CUR, [NE, KY, SI, LA, TR],
 'Kyjov town line 673: from the hospital by the bus station round the town and back. The real buses: hospital 13:18 and 14:45 to Traktorka, Traktorka '
 '14:15 to the hospital, Langobardská 15:50 round to Langobardská, and bus station 17:23 to the hospital. Here all run between the hospital and '
 'Traktorka, and on the way back they call at Langobardská before the hospital, as the real 8:33 does. Simplified: every 90, one bus, no real trip more '
 'than 5 minutes from its slot; before 22 Dec these trips were typed on the card of 672, on buses that changed number.',
 sim('673', 90, 'Every 90: hospital 13:19, 14:49, 16:19, 17:49 and 19:19 – round the town – Traktorka, 25 minutes; Traktorka 12:50, 14:20, 15:50, 17:20 and 18:50 – '
     'round the town – Langobardská – hospital, 27 minutes. One bus.',
     leg(NE, TR, '13:19', sp=348),
     # skip: the trips from the hospital, which pass the bus station too (on the row above)
     leg(TR, NE, knot=KY, knot_at=['15:53'], knot_rt=3, core_to=SI, skip=['5:20', '13:18', '14:45'], stops=path(344)[:-1] + IN, rt=27)))

# ------------------------------------------------------------------------------------------------ Hodonín town lines
CUR = '901'; BP, HR2 = 'Hodonín, Bažantnice penzion', 'Hodonín, hřbitov'
line(CUR, [BP, 'Hodonín, železniční stanice', 'Hodonín, Na Pískách', HR2, HO],
 'Hodonín town line 1: Bažantnice – railway station – hospital – cemetery every half hour (Bažantnice :00 / :30, cemetery :00 / :30). Trips from the bus'
 ' station (12:13, 12:53, 14:13, 15:23, 18:53, 19:33) and to it (from the cemetery 12:40, 14:40, 15:00, 18:00, 18:20) run by the shopping centre (u '
 'cukrovaru) and Albert, which have no other bus. Eight trips at uneven minutes go round by Brněnská and Na Pískách. On 901 itself the slots Bažantnice 13:00, 13:30, 14:30 and 18:00 and cemetery 14:30 and 18:30 have no real bus. Simplified: the bus station line '
 'runs every 60 by Na Pískách, so both places have a bus every hour; before 22 Dec it was typed every 480 with two departures each way, and Na Pískách '
 'was a line with one. The records show 1BS1900 on 901 and 902 and 2BL5048 on 901 and 903 on the same day; joined and apart need the same buses, so they'
 ' stay apart.',
 sim('901', 30, 'Bažantnice, penzion – cemetery, 28 minutes; back 25 minutes.', leg(BP, HR2, 0), leg(HR2, BP, 0)),
 sim('901 autobusové nádraží', 60, 'Every 60: bus station :13 – shopping centre – Albert – Bažantnice – Na Pískách – railway station – cemetery, 40 minutes; cemetery :20 back the same '
     'way, 38 minutes. Two buses.',
     leg(HO, HR2, 13, sp=57), leg(HR2, HO, 20, sp=50)),
 anchor='16:00')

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
 'Hodonín – Rohatec – Sudoměřice – Strážnice – Vnorovy – Veselí nad Moravou, every half hour: Hodonín 12:50 to 15:20 at :20 and :50, and 17:20, Veselí '
 '13:04, 13:39 to 15:39 at :09 and :39, and 17:39. From 15:50 most Hodonín buses end at Strážnice (15:50, 16:20, 16:50, 18:20, back 16:30, 17:00); here '
 'they go on to Veselí. Off the pattern: a second bus at Hodonín 13:20 to Strážnice, Úprkova and its 14:00 back. The short trips Hodonín – Rohatec, '
 'Soboňky (12:50, 19:20, back 13:15, 19:45) are a line of their own, with the Veselí 15:39, which goes in to Soboňky at 16:25. Simplified: every 30; before 22 Dec it was typed every 480 with seven departures each '
 'way.',
 sim('911', 30, 'Every 30: Hodonín :20 and :50 – Strážnice – Veselí nad Moravou, 59 minutes; Veselí :09 and :39 back, 59 minutes. Five buses.',
     leg(HO, VE, 20, core_to=SA, sp=27), leg(VE, HO, knot=SA, knot_at=[30], knot_rt=21, sp=24)),
 sim('911 Soboňky', 480, 'Hodonín – Rohatec, Soboňky, 23 minutes each way: Hodonín 12:50, 15:57 and 19:20, Soboňky 13:15, 16:25 and 19:45. The three buses back leave Soboňky at the real minutes; the 15:57 stands for the Veselí 15:39, which calls there on its way to Hodonín. One bus.',
     leg(HO, 'Rohatec, Soboňky', ['12:50', '15:57', '19:20'], sp=103), leg('Rohatec, Soboňky', HO, ['13:15', '16:25', '19:45'], sp=104), window=['12:30', '20:00']))

CUR = '912'; BZ = 'Bzenec, železniční stanice'
line(CUR, [HO, 'Ratíškovice', 'Vracov, obecní úřad', BZ],
 'Hodonín – Ratíškovice – Vacenovice – Vracov – Bzenec, railway station. The real buses leave Hodonín at 12:10, 14:30, 15:10, 16:10 and 17:20 and Bzenec at 13:03, 14:13, 15:13 and 17:13. '
 'Simplified: every 90, one bus. The 18:17 from Bzenec runs on at Ratíškovice as 159 to Mutěnice '
 '(912 + 159).',
 sim('912', 90, 'Every 90: Hodonín 12:10, 13:40, 15:10, 16:40, 18:10 and 19:40 – Bzenec, 42 minutes; Bzenec 12:54, 14:24, 15:54, 17:24 and 18:54 back, 42 minutes. One bus.',
     leg(HO, BZ, '15:10', sp=15), leg(BZ, HO, '14:24', sp=14)),
 sim('912 + 159', 480, 'One bus: Bzenec 18:17 as 912 to Ratíškovice, on at 18:37 as 159 through Dubňany to Mutěnice (19:04). The timetable does not say how it gets back; '
     'here it goes back to Bzenec without passengers.',
     leg(BZ, 'Ratíškovice', '18:17', sp=102), leg8('159', 'Ratíškovice', 'Mutěnice, škola', sp=32, note='the bus runs on as 159'), empty('Mutěnice, škola', BZ, 30), window=['18:00', '19:30']),
 anchor='16:00')

CUR = '913'; CK = 'Čejkovice, u kostela'
line(CUR, [HO, 'Dolní Bojanovice, horní zastávka', CK, CE],
 'Hodonín – Dolní Bojanovice – Starý Poddvorov – Čejkovice – Čejč, hourly: Hodonín 13:52, 14:32, 14:52, 15:52, 16:52, 18:52 and 19:52, Čejč 12:24, 12:54, 14:54, 15:24, '
 '16:24, 17:24, 18:54 and 19:54. Short trips Hodonín – Čejkovice (12:52, 14:10, 15:22, 17:32, back 14:04, 14:44) are their own line; Hodonín 13:47 to '
 'Dolní Bojanovice and its 14:03 back are on the road of both. Simplified: every 60 and every 120; before 22 Dec it was typed every 480 with seven '
 'departures each way, and the short trips were left off.',
 sim('913', 60, 'Every 60: Hodonín :52 – Čejkovice – Čejč, 44 minutes; Čejč :54 back, 44 minutes. Two buses.',
     leg(HO, CE, 52), leg(CE, HO, 54)),
 sim('913 Čejkovice', 120, 'Every 120: Hodonín :22 in odd hours – Dolní Bojanovice – Čejkovice, 34 minutes; Čejkovice :34 in even hours back, 34 minutes. One bus.',
     leg(HO, CK, '15:22', notvia=[CE], sp=13), leg(CK, HO, '14:34', notvia=[CE], sp=102)),
 anchor='16:00')

CUR = '572'; LJ = 'Lanžhot, Jednota'
line(CUR, [BA, 'Lanžhot, Náměstí', 'Tvrdonice, náměstí', 'Týnec, váha', 'Moravská Nová Ves, železniční stanice', HO],
 'Břeclav – Kostice – Lanžhot – Tvrdonice – Týnec – Moravská Nová Ves – Mikulčice – Lužice – Hodonín, about every half hour: Břeclav 12:45, 13:45, '
 '14:23, 14:57, 15:17, 15:47, 16:20, 16:45, 17:20, 17:45 and 18:45, Hodonín :18 from 12:18 to 19:18 and :48 from 13:48 to 15:48. Four of the buses from '
 'Břeclav (14:23 to 15:47) go by Kostice, Břeclavská and kaplička instead of the centre of Lanžhot; those two stops have 572 Týnec; the four real direct buses to Moravská Nová Ves station, Lužice and Hodonín are not typed (change at Tvrdonice or Týnec). 572 Týnec stands for the'
 ' short trips Břeclav – Týnec (12:40, 14:47, back 13:11, 15:11). Trips to Lanžhot, Jednota are their own line (Jednota has no other bus). '
 'The trips to and from Tvrdonice, MŠ (14:13, 15:32, back 14:48) and the Hodonín 16:48 to Tvrdonice are on the road of the line. The Břeclav 14:13 and 14:23 call at Gumotex, which here has the town lines and 570 Dolní Věstonice. Simplified: every 30; '
 'before 22 Dec it was typed every 480 with eight departures each way.',
 sim('572', 30, 'Every 30: Břeclav :17 and :47 – Lanžhot – Tvrdonice – Moravská Nová Ves – Hodonín, 57 minutes; Hodonín :18 and :48 back, 57 minutes. Four buses.',
     leg(BA, HO, 17, sp=43), leg(HO, BA, 18, sp=48)),
 sim('572 Týnec', 120, 'Every 120: Břeclav :50 in even hours – Kostice, Břeclavská and kaplička – Tvrdonice – Týnec, 18 minutes; Týnec :11 in odd hours back the same way, 18 '
     'minutes. One bus.',
     leg(BA, 'Týnec, váha', '14:50', notvia=[HO], sp=57), leg('Týnec, váha', BA, '15:11', notvia=[HO], sp=136)),
 sim('572 Lanžhot', 480, 'Břeclav – Kostice – Lanžhot, Jednota, 12 minutes each way: Břeclav 12:40, 14:32, 15:02 and 16:02 as they run (the 12:40 goes on to Týnec), Lanžhot 14:48 and 15:18; the ways back at 12:56 and 16:18 have no real bus. One bus.',
     leg(BA, LJ, ['12:40', '14:32', '15:02', '16:02'], notvia=[HO]), leg(LJ, BA, ['12:56', '14:48', '15:18', '16:18'], notvia=[HO]), window=['12:30', '16:30']))

CUR = '159'; MU = 'Mutěnice, škola'; RA, RS = 'Ratíškovice', 'Rohatec, Soboňky'
line(CUR, [PO, CK, MU, DK, RA, RS],
 'Podivín – Velké Bílovice – Čejkovice – Mutěnice – Dubňany – Ratíškovice – Rohatec, in pieces. Mutěnice – Dubňany, kostel about once an hour (Mutěnice '
 '14:09, 15:09, 16:09, then :11 to 19:11, Dubňany 12:30, 14:59, 16:30, 17:30, 19:30); the 14:09 and 15:09 go on to Ratíškovice, the 14:59 comes from there, and one bus runs Ratíškovice 15:53 to Dubňany. The Rohatec round (13:01, back 14:14) is its own line: Rohatec, Kolonie, rozcestí k železniční stanici has'
 ' no other bus. Through buses: Podivín 15:16 to Čejkovice is the bus of 550, 570 and 555 from Mikulov (card 570); Ratíškovice 18:37 to Mutěnice is the '
 '912 bus (card 912). Podivín 16:16 and 18:16 to Mutěnice and the 17:05 back are a line of their own, 159 Podivín: no other line has the road Čejkovice – Mutěnice. The list of real departures from Ratíškovice below is read at Dubňany, kostel (:45) and moved 6 minutes earlier. Simplified: every 60 by Jarohněvice, all the way to Ratíškovice; before 22 Dec it was typed every 480 with four departures each way, Mutěnice – Dubňany only.',
 sim('159', 60, 'Every 60: Mutěnice, škola :09 – Jarohněvice – Dubňany – Ratíškovice, 27 minutes; Ratíškovice :39 back (Dubňany, kostel :45), 27 minutes. One bus.',
     leg(MU, RA, 9, core_to=DK, notvia=[RS], sp=13), leg(RA, MU, knot=DK, knot_at=[45], knot_rt=6, notvia=[RS], skip=['18:37'], sp=32)),
 sim('159 Rohatec', 480, 'Mutěnice 13:01 – Dubňany – Ratíškovice – Rohatec, Soboňky (42 minutes), back at 14:14 (42 minutes). One bus.',
     leg(MU, RS, '13:01'), leg(RS, MU, '14:14'), window=['13:00', '15:00']),
 sim('159 Podivín', 480, 'Podivín 16:16 and 18:16 – Velké Bílovice – Čejkovice – Mutěnice, křižovatka, 35 minutes; back 34 minutes at the real 17:05 and at 19:05, when no bus runs. One bus.',
     leg(PO, 'Mutěnice, křižovatka', ['16:16', '18:16'], sp=21), leg('Mutěnice, křižovatka', PO, ['17:05', '19:05'], sp=28), window=['16:00', '19:30']),
 anchor='17:00')

# ------------------------------------------------------------------------------------------------ Strážnice, Veselí nad Moravou
CUR = '920'; RJ, TL = 'Radějov', 'Tvarožná Lhota, Lučina'
line(CUR, [SA, RJ, TL],
 'Strážnice – Radějov (8 minutes) and on to Tvarožná Lhota, Lučina (17 minutes). To Radějov: Strážnice 13:00, 14:00, 14:30, 15:00, 16:30 and 19:00 (the '
 '14:00 comes from the school), back 13:16, 14:26, 14:46, 15:16 and 16:46. To Lučina: 12:00, 13:40, 15:30 and 17:00, back 12:37, 14:07, 16:07 and 17:37.'
 ' Simplified: two plain lines, Radějov every 60 and Lučina every 120; before 22 Dec one line every 480 ran both in turn with three rounds.',
 sim('920', 60, 'Every 60: Strážnice :00 – Radějov, 8 minutes; Radějov :46 back, 8 minutes. One bus.',
     leg(SA, RJ, 0, notvia=[TL], sp=19), leg(RJ, SA, 46, notvia=[TL], sp=22)),
 sim('920 Lučina', 120, 'Every 120: Strážnice :30 in odd hours – Radějov – Tvarožná Lhota, Lučina, 17 minutes; Lučina :07 in even hours back, 17 minutes. One bus.',
     leg(SA, TL, '15:30'), leg(TL, SA, '16:07')),
 anchor='16:00')

CUR = '931'
line(CUR, [VE, 'Hroznová Lhota, obecní úřad', 'Kněždub', 'Tvarožná Lhota', SA],
 'Veselí nad Moravou – Hroznová Lhota – Kněždub – Tvarožná Lhota – Strážnice. The real buses leave Veselí at :19 every hour and at 14:49, Strážnice at :07 from 12:07 to 15:07 (two at 14:07, one of them '
 'from the school at 13:58), then at 14:37, 15:37, 16:37, 17:37 and 18:47. Simplified: every 45, two buses.',
 sim('931', 45, 'Every 45: Veselí 12:34, 13:19, 14:04, 14:49 and so on – Strážnice, 35 minutes; Strážnice 12:37, 13:22, 14:07, 14:52 and so on back, 37 minutes. Two buses.',
     leg(VE, SA, '13:19', sp=85), leg(SA, VE, '15:37', sp=22)), anchor='16:00')

CUR = '930'; JA, HLZ, HLK, KZ = 'Javorník', 'Hroznová Lhota, zdravotní středisko', 'Hroznová Lhota, kostel', 'Kuželov, točna'
line(CUR, [VE, HLK, 'Lipov', 'Velká nad Veličkou', JA, 'Nová Lhota, horní zastávka'],
 'Veselí nad Moravou – Hroznová Lhota – Tasov – Lipov – Louka – Velká nad Veličkou – Javorník – Nová Lhota, about hourly: Veselí 13:03, 13:48, 14:19, '
 '14:49, 15:19, 15:49, 16:26, 16:56, 17:56 and 18:56, back past Javorník at 14:06, 14:25, 15:20, 16:25, 17:20 and 18:25. Some buses turn at Tasov, '
 'Louka, Velká or Javorník, some at Nová Lhota, horní zastávka, and the others go on to Vápenky. Through buses at Hroznová Lhota with 940 to Kuželov: '
 'Veselí 11:49 and 14:50 on to Kuželov, Kuželov 12:24 and 17:38 on to Veselí, one bus (930 + 940, on the card of 940). Simplified: one line every 45 the'
 ' whole way to Vápenky by horní zastávka, as the real 17:56 runs, and by the Lipov school stop as the 13:03 and 13:48 do; before 22 Dec two lines every 480 had five departures each way.',
 sim('930', 45, 'Every 45: Veselí 12:11, 12:56, 13:41, 14:26 and so on – Velká nad Veličkou – Javorník – Nová Lhota, horní zastávka – Vápenky, 76 minutes; Vápenky at the same minutes back the same way, '
     '79 minutes (past Javorník 29 minutes later). Four buses.',
     leg(VE, 'Nová Lhota, Vápenky', '14:26', core_to='Lipov', stops=[y for x in path(31) for y in ([x, S('Lipov, škola')] if x == 'Lipov' else [x])], rt=76), leg('Nová Lhota, Vápenky', VE, knot=JA, knot_at=['14:55'], knot_rt=29, sp=18)))

CUR = '940'
line(CUR, [KZ, 'Hrubá Vrbka, ZD', HLZ],
 'Kuželov – Hrubá Vrbka – Hroznová Lhota. Two round trips run through to and from Veselí as 930: Veselí 11:49 and 14:50, back from Kuželov at 12:24 and '
 '17:38 (930 + 940). Between them two round trips turn at Hroznová Lhota: Kuželov 15:38 and 16:31, Hroznová Lhota 16:06 and 17:09, by Malá Vrbka (the '
 'real 15:38 goes straight). Simplified: the through trips and the short ones are two lines; before 22 Dec this was one bus every 480 with 12 rows.',
 sim('940', 480, 'Kuželov – Malá Vrbka – Hroznová Lhota, 26 minutes; back 25 minutes. Kuželov 15:38 and 16:31, Hroznová Lhota 16:06 and 17:09, as they run. One bus; at '
     '16:31 it leaves Kuželov in the minute it arrives, as in the timetable.',
     leg(KZ, HLZ, ['15:38', '16:31'], sp=43, lay=0), leg(HLZ, KZ, ['16:06', '17:09'], sp=44, skip=['12:02', '15:06']), window=['15:30', '18:00']),
 sim('930 + 940', 480, 'One bus: Veselí 11:49 and 14:50 as 930 to Hroznová Lhota, on at 12:02 and 15:06 as 940 to Kuželov; back at 12:24 and 17:38 as 940, on at Hroznová '
     'Lhota as 930 to Veselí. The midday round repeats after 8 hours, so the line also leaves Veselí at 19:49, when no bus runs. The real 15:06 goes by Malá'
     ' Vrbka; here it goes straight, as the 12:02 does.',
     leg8('930', VE, HLZ, ['11:49', '14:50'], sp=13), leg(HLZ, KZ, ['12:02', '15:06'], sp=8, lay=0, note='the bus runs on as 940'), leg(KZ, HLK, ['12:24', '17:38'], sp=7),
     leg8('930', HLK, VE, sp=16, note='the bus runs on as 930'), window=['11:30', '18:30']))

CUR = '932'; SU, NLH = 'Suchov, točna', 'Nová Lhota, horní zastávka'
line(CUR, [VE, 'Blatnice pod Svatým Antonínkem, křižovatka', SU, NLH],
 'Veselí nad Moravou – Blatnice – Suchov – Nová Lhota. To Suchov, točna: Veselí 12:19, 13:29, 14:49, 16:19, 18:24 and 19:24, back 12:52, 14:03, 15:52 '
 'and 19:31, most of them out by Boršice u Blatnice. On past Suchov to Nová Lhota, horní zastávka: Veselí 14:09 and 15:19, back 15:05 and 16:10; to '
 'Vápenky through the mlýny 17:19, back 18:07 (and 12:57). One bus runs Nová Lhota 15:19, back 16:10, then Vápenky 17:19, back 18:07: 932 Vápenky. The Veselí 14:09 and the '
 'Nová Lhota 15:05 are a line of their own, 932 Nová Lhota. '
 'Simplified: Suchov every 60; before 22 Dec it was typed every 480 with three departures each way.',
 sim('932 Suchov', 60, 'Every 60: Veselí :19 – Boršice u Blatnice – Suchov, točna, 33 minutes; Suchov :52 back by the straight road, 24 minutes. One bus; it leaves Suchov in '
     'the minute it arrives, as the real 12:52 does.',
     leg(VE, SU, 19, notvia=[NLH, 'Nová Lhota, Vápenky'], sp=11), leg(SU, VE, 52, notvia=[NLH, 'Nová Lhota, Vápenky'], lay=0, sp=12)),
 sim('932 Vápenky', 480, 'One bus as it runs: Veselí 15:19 to Nová Lhota, horní zastávka (36 minutes), back 16:10 (45 minutes); Veselí 17:19 through '
     'Javorník and the Petruchovy and Podhajské mlýny to Nová Lhota, Vápenky (41 minutes), back 18:07 (39 minutes).',
     leg(VE, NLH, '15:19', only=['15:19']), leg(NLH, VE, '16:10', only=['16:10']), leg(VE, 'Nová Lhota, Vápenky', '17:19', only=['17:19']),
     leg('Nová Lhota, Vápenky', VE, '18:07', only=['18:07']), window=['15:00', '18:30']),
 sim('932 Nová Lhota', 480, 'Veselí – Boršice u Blatnice – Suchov – Nová Lhota, horní zastávka, 45 minutes each way: Veselí 14:09 and Nová Lhota 15:05 as they run. Nová Lhota 13:00 stands for the 12:57 from Vápenky (at '
     'the mills and at Suchov at its minutes) and at Boršice for the 14:03 from Suchov; Veselí 11:49 (and 19:49) is its way out and has no real bus. One bus.',
     leg(VE, NLH, ['11:49', '14:09'], sp=13), leg(NLH, VE, ['13:00', '15:05'], sp=16), window=['11:30', '16:00']))

CUR = '933'; ZE = 'Žeravice, obecní úřad'; UO = 'Uherský Ostroh, Dyas'
line(CUR, [VE, 'Moravský Písek, obecní úřad', 'Domanín, obecní úřad', 'Syrovín', ZE],
 'Veselí nad Moravou – Moravský Písek – Domanín – Těmice – Syrovín – Žeravice. Veselí 13:12, 14:33, 15:32, Žeravice 12:16, 12:46, 14:32, 15:11, 16:06, 18:26 (at Žeravice 3 '
 'arrive and 6 leave, 12:00-19:00): timed at the rate into Žeravice, three each way. Off the pattern: Žeravice 12:16, 12:46, 15:11 and Těmice 18:32. The short round to Uherský Ostroh '
 '(13:03, back 13:24) is its own line: Hutník, Chaloupky, Břestek, Milokošť and Uherský Ostroh have no other bus.',
 sim('933', 90, 'Every 90: Veselí 12:32, 14:02, 15:32, 17:02 and 18:32 – Moravský Písek – Domanín – Žeravice, 42 minutes; Žeravice 13:16, 14:46, 16:16, 17:46 and 19:16 back, 42 minutes. One bus.',
     leg(VE, ZE, '15:32', sp=5), leg(ZE, VE, '13:16', sp=8)))

CUR = '934'
line(CUR, [VE, 'Bzenec, náměstí', 'Domanín, obecní úřad', 'Syrovín', ZE],
 'Veselí nad Moravou – Bzenec – Syrovín – Žeravice, about hourly: Veselí 12:38, 13:35, 14:08, 14:48, 16:38 and 18:38, Žeravice 12:35, 13:27, 15:22, '
 '16:35 and 17:37; one trip out goes by Ořechov, which has no other bus. Bzenec – Žeravice: Bzenec 12:02, 16:10 and 18:20, Žeravice 15:07 and 19:57. '
 'About half of the buses go round by Domanín (also on 933). The short trips Bzenec – Domanín – Moravský Písek and Veselí 17:33 to Bzenec are on the '
 'road of the lines. Simplified: 934 every 60 out by Ořechov, and 934 Bzenec every 120 by Domanín; before 22 Dec one line was typed every 480 with five '
 'departures each way.',
 sim('934', 60, 'Every 60: Veselí :38 – Bzenec – Ořechov – Žeravice, 60 minutes; Žeravice :40 back by the straight road, 47 minutes. Two buses.',
     leg(VE, ZE, 38, sp=69), leg(ZE, VE, 40, sp=102)),
 sim('934 Bzenec', 120, 'Every 120: Bzenec, railway station :10 in even hours – Domanín – Syrovín – Žeravice, 31 minutes; Žeravice :07 in odd hours back, 31 minutes. One bus.',
     leg(BZ, ZE, '16:10', notvia=[VE], sp=103), leg(ZE, BZ, '15:07', notvia=[VE], sp=20)))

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
 'Břeclav town line 561: bus station – Poštorná – Charvátská Nová Ves, about every half hour: bus station 12:10, 12:40, 13:00, 13:55, 15:40, 16:10, '
 '16:40, 17:05 and 17:40, back 12:35, 12:55, 15:05, 15:39, 16:00, 16:35, 17:05, 18:05, 18:50 and 19:35. Some buses start at Gumotex (14:16, 14:36, '
 '15:06, 18:06, 19:06) or end there (from Charvátská Nová Ves 13:30, 14:10, 14:45, 17:35): their own line. Simplified: both every 60, together every '
 'half hour; before 22 Dec they were typed every 480 with eight and four departures each way.',
 sim('561', 60, 'Every 60: bus station :40 – Charvátská Nová Ves, Obránců míru, 14 minutes; Charvátská Nová Ves :05 back, 13 minutes. One bus.',
     leg(BA, CNV, 40, notvia=[GU]), leg(CNV, BA, 5, notvia=[GU])),
 sim('561 Gumotex', 60, 'Every 60: Gumotex :06 – bus station – Charvátská Nová Ves, 18 minutes; Charvátská Nová Ves :35 back to Gumotex, 16 minutes. One bus.',
     leg(GU, CNV, 6), leg(CNV, GU, 35)))

CUR = '562'; MH = 'Břeclav, Městský hřbitov'
line(CUR, [MH, BA, CNV], 'Břeclav town line 562: town cemetery – Poštorná – Charvátská Nová Ves, hourly: cemetery :20, Charvátská Nová Ves :55 (2 minutes after arriving).',
 sim('562', 60, 'Cemetery – Charvátská Nová Ves, 33 minutes; back 34 minutes.', leg(MH, CNV, 20), leg(CNV, MH, 55, lay=2)))

CUR = '563'; FO = 'Břeclav, Poštorná, FOSFA'
line(CUR, [BA, FO],
 'Břeclav town line 563: bus station – Poštorná, FOSFA. The buses of 568 come out to FOSFA by their road and go back as 563 (13:55 / 14:20, 15:05 / 15:50, 16:05 / 16:27, '
 '17:15 / 17:40). Everyone gets off at FOSFA, and joined they need as many buses as apart, so they are typed apart: those four 563 trips are the line 563 FOSFA (its bus '
 'comes out to FOSFA without passengers), the 568 trips are on the card of 568. The 12:08 from FOSFA, really a 568 by Hlavní and Valtická, is on 563 FOSFA too. At 16:27 the real bus changes number at FOSFA in the minute it arrives. '
 'The rest of 563 is typed as it runs: bus station 12:58, 13:23 (by poliklinika, on 562), 14:38, 18:00, FOSFA 13:10, 13:40, 14:50, 18:20.',
 sim('563', 480, 'Bus station – FOSFA, 12 to 16 minutes each way. As it runs.', leg(BA, FO, ['12:58', '13:23', '14:38', '18:00']), leg(FO, BA, ['13:10', '13:40', '14:50', '18:20']),
     window=['12:30', '18:30']),
 sim('563 FOSFA', 480, 'FOSFA – bus station, 12 minutes: the 12:08 and the four trips the 568 buses run back (14:20, 15:50, 16:27, 17:40); out to FOSFA without passengers.',
     empty(BA, FO, 12), leg(FO, BA, ['12:08', '14:20', '15:50', '16:27', '17:40'], only=['12:08', '14:20', '15:50', '16:27', '17:40']), window=['13:30', '18:00']))
CUR = '568'
line(CUR, [BA, FO],
 'Bus station – Jana Skácela – Hraniční – Poštorná, FOSFA: 13:55, 15:05, 16:05, 17:15. The buses go back as 563 (card of 563); everyone gets off at FOSFA, and joined '
 'they need as many buses as apart, so the lines are apart. At 16:27 the real bus changes number at FOSFA in the minute it arrives (the 16:05 arrives at 16:27). '
 'The 12:08 from FOSFA is on 563 FOSFA, by the short road.',
 sim('568', 480, 'Bus station – FOSFA by Jana Skácela and Hraniční, 22 minutes, four times as they run; back to the bus station without passengers.',
     leg(BA, FO, ['13:55', '15:05', '16:05', '17:15'], only=['13:55', '15:05', '16:05', '17:15']), empty(FO, BA, 12), window=['13:30', '18:00']))

CUR = '564'; SBL = 'Břeclav, Stará Břeclav, křižovatka Ladná'
line(CUR, [MH, 'Břeclav, náměstí TGM městský úřad', SBL],
 'Břeclav town line 564: town cemetery – náměstí TGM – Stará Břeclav, one bus every hour: cemetery :46, Stará Břeclav :13, turning there in the same minute.',
 sim('564', 60, 'Cemetery – Stará Břeclav, křižovatka Ladná, 27 minutes; back 26 minutes.', leg(MH, SBL, 46), leg(SBL, MH, 13, lay=0)))

CUR = '565'
line(CUR, [MH, 'Břeclav, Sovadinova', SBL],
 'Břeclav town line 565: town cemetery – Sovadinova – Stará Břeclav, one bus every hour: cemetery :30, Stará Břeclav :45, turning there in the same minute. '
 'The 12:35 and 19:35 start at the bus station. The 14:12 from the cemetery and the 14:27 back to the bus station are not typed.',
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
 'Břeclav town line 569: Stará Břeclav – Poštorná – Charvátská Nová Ves, about hourly: Stará Břeclav :01 (14:11, 15:15, 18:17), Charvátská Nová Ves :25 (13:15, 14:40, 17:19), eight each way, two buses.',
 sim('569', 480, 'Stará Břeclav – Charvátská Nová Ves, 23 to 30 minutes; back 23 to 32 minutes. Eight each way as they run.',
     leg(SBL, CNV, ['12:01', '13:01', '14:11', '15:15', '16:01', '17:01', '18:17', '19:01']), leg(CNV, SBL, ['12:25', '13:15', '14:40', '15:25', '16:25', '17:19', '18:25', '19:25']), window=['12:00', '19:30']))

# roads of single typed trips that differ from the stop list the row follows (audit-path.txt): said on the card
ROADS = {
 '660': 'The 14:46 from Kyjov goes round by Zdravá Voda, osada. The 12:06, 13:06 and 14:06 call at Žarošice, za školou, one minute from škola.'}
for L_, t_ in ROADS.items(): LINES[L_]['note'] += ' ' + t_
# card texts after the independent review of 18 Dec 2026 (they replace the first wording of these cards)
NOTE = {
 '902': 'Hodonín town line 2: railway station – EHO – Nesyt, three round trips 13:45 to 16:05 by one bus, typed as they run. The records show bus 1BS1900 on 901 and 902 on '
        'the same day; joined and apart need the same buses, so they stay apart.',
 '903': 'Hodonín town line 3: a loop from the railway station by Šumná, Brandlova and Janáčkova, in the afternoon only at 13:15; its stops have no other bus. The records show '
        'bus 2BL5048 on 901 and 903 on the same day; joined and apart need the same buses, so they stay apart.',
 '540': 'Mikulov – Dolní Dunajovice – Perná – Dolní Věstonice – Strachotín – Hustopeče, nine buses each way: Hustopeče :01 from 12:01 to 19:01 and 14:31, Mikulov :12 from 14:12 to 19:11, and 12:07, 13:27 '
        'and 14:27. Dolní Dunajovice, Jednota has three buses each way (Hustopeče 14:31, 16:01 and 18:01, Mikulov 12:07, 13:27 and 14:27). Simplified: 540 every 60, by Jednota on the way to Mikulov, and '
        '540 Jednota every 120, by Jednota both ways.',
 '933': 'Veselí nad Moravou – Moravský Písek – Domanín – Těmice – Syrovín – Žeravice. The real buses leave Žeravice at 12:16, 12:46, 14:32, 15:11, 16:06 and 18:26 and Veselí at 13:12, 14:33, 15:32 and 18:32 '
        '(to Těmice). Simplified: every 90, one bus. The Žeravice 12:46 and the Veselí 14:33 and 18:32 go by Uherský Ostroh. The round Hutník u školy 13:03 – Uherský Ostroh, Dyas and back '
        '13:24 is listed: Chaloupky, Břestek, Milokošť and Uherský Ostroh are on line 956 of the Uherskohradišťsko page; Veselí, Hutník u školy (two trips) '
        'is on the To check list.',
 '668': 'Kyjov – Kostelec – Čeložnice, hourly by one bus: Kyjov :53 (13:55), Čeložnice :23 from 15:23. The 17:23 slot is the real 17:13 (10 minutes later; To check). '
        'Typed slots with no real bus: Čeložnice 13:23, 14:23, 18:23, Kyjov 17:53, 18:53. Off the pattern: 13:08, 14:08, 18:33.',
 '174': 'Mikulov – Březí – Novosedly – Drnholec – Hrušovany nad Jevišovkou, two buses with no repeating minute: Mikulov 13:07, 14:12, 15:07, 17:17 and 18:07, Hrušovany 12:51, 15:08, 16:01 '
        'and 18:11 as they run (the 15:08 starts at Lidická VÚPP). The 13:07 really turns at Jevišovka (back 13:48); here it runs on to Hrušovany and leaves there at 14:01. Drnholec 19:45 – Nový Přerov is the bus '
        'of 530 from Vranovice running on; 530 runs every hour on the Brno-venkov sheet, so the two stay apart, and this line has no bus at Drnholec then: the trip is '
        'a line of its own, 174 19:45.'}
for L_, t_ in NOTE.items(): LINES[L_]['note'] = t_
for L_, t_ in {'106': ('at Kyjov 7 arrive and 4 leave', 'at Kyjov 5 arrive and 4 leave')}.items(): LINES[L_]['note'] = LINES[L_]['note'].replace(*t_)
EXTRA = {
 '910': ' The 14:16 from Hodonín ends at Strážnice; the every-two-hours slot runs on to Veselí anyway (approximate, on that slot only).'}
for L_, t_ in EXTRA.items(): LINES[L_]['note'] += t_
for L_, a_, b_ in (('556', "Off the pattern: the peak extras Hodonín 14:26 and 15:26 and Podivín 12:45 and 14:45, and", "Off the pattern: Hodonín 14:26 and 15:26, Podivín 12:45 and 14:45 (peak extras), and"),):
    LINES[L_]['note'] = LINES[L_]['note'].replace(a_, b_)
# ghost slots of the interval rows, 13:00-19:00, from the last run's schedule.json (rerun twice after a design change)
EXN = {L_: f' Typed exactly (13:00-19:00) it would need {n_} buses.' for L_, n_ in (('571', 3), ('566', 2))}
EXN.update({L_: f' Typed exactly it would not balance ({t_} real departures 13:00-19:00), so the interval stays.' for L_, t_ in (('106', '9 out, 5 back'), ('901', '12 out, 13 back'), ('920', '5 / 5 / 3 / 3'), ('567', '11 each way, more than 8 slots'), ('573', '5 out, 4 back'), ('556', '4 out, 5 back'))})
BYHAND = ('668', '556', '664', '521', '574', '671', '672', '673', '109', '159', '522', '541', '561', '572', '585', '642', '655', '660', '662', '663', '665', '666', '901', '911', '913', '920', '930', '932', '934',
          '540', '542', '912', '931', '933')          # their slots without a real bus are under To check, written by hand (109 Hodonín too)
_sp = os.path.join(ROOT, 'data', 'derived', 'schedule.json')
if os.path.exists(_sp):
    _S = json.load(open(_sp, encoding='utf-8'))
    for L_, x_ in _S.items():
        if L_.startswith('_') or L_ not in LINES or L_ in BYHAND: continue
        gh = []
        for s_ in x_['sim']:
            if s_['every'] >= 480 or s_['name'] in ('109 Hodonín', '556 Lužice', '550 Mikulov', '570 Dolní Věstonice'): continue        # under To check
            for g_ in s_['legs']:
                if g_['untimed']: continue
                for t0 in range(780, 1140):
                    if t0 % s_['every'] in g_['real'] and not any(abs(t['d'] - t0) <= 3 for t in g_['trips']):
                        gh.append(f"{g_['fr'].split(', ')[-1]} {t0 // 60}:{t0 % 60:02d}")
        if gh: LINES[L_]['note'] += ' Approximate: typed slots with no real bus 13:00-19:00: ' + ', '.join(gh) + '.' + EXN.get(L_, '')
c['lines'] = LINES
c['owner_checks'] = [
 ['933', 'Veselí nad Moravou, Hutník u školy has two trips a day (13:03 and 14:28 start there) and no other bus; every other stop of the 13:03 round is on 933 or on 956 (Uherskohradišťsko). The Veselí 18:32 goes by Uherský Ostroh and ends at Těmice.', 'a line Hutník u školy – Uherský Ostroh, Dyas and back every 480 (13:03 / 13:24), 1 bus.'],
 ['668', 'The 17:23 slot from Čeložnice stands for the real 17:13.', 'type 668 as it runs every 480 (Kyjov 13:55, 14:53, 15:53, 16:53, 18:33, Čeložnice 13:08, 14:08, 15:23, 16:23, 17:13), 2 buses instead of 1.'],
 ['664', 'The main road is typed every 30, 4 buses. 5 of the 12 real buses from Hodonín and 5 of the 11 from Kyjov are on their minute; Hodonín 12:49, 14:20 and 14:50 are 4 to 5 minutes off, and Hodonín 12:05, 13:05, 13:35, 15:35 and '
  'Kyjov 12:14, 13:44, 14:34, 15:04, 15:44, 16:14 are 10 minutes off. No real bus within 10 minutes of Hodonín 17:45, 18:45, 19:45 and Kyjov 13:24, 17:54, 18:54, 19:24, 19:54. 664 Tomáš is typed as it runs, 3 buses.',
  'every real departure of the main road typed: 12 from one end do not fit one row, so two lines every 480 with the same ends, 6 buses instead of 4. 664 Tomáš every 120 (Hodonín 14:10, Kyjov 14:51): 1 bus instead of 3, '
  'with the real 14:26, 14:35 and 15:05 25 to 55 minutes from a slot.'],
 ['521', 'Hrušovany is typed every 90, 1 bus: Hustopeče 13:51, 15:21 and Hrušovany 14:35, 16:05 are real; the real Hustopeče 14:21, 14:51, 15:41 and Hrušovany 12:35, 15:05, 15:35 are 20 to 30 minutes from a slot, and Hustopeče 12:21, 16:51, '
  '18:21, 19:51 and Hrušovany 13:05, 17:35, 19:05 have no real bus. Židlochovice is typed every 60, 1 bus: the eight real trips are within 2 minutes; Hustopeče 12:21 to 15:21 and Židlochovice 12:53, 14:53, 15:53, 19:53 have no real bus. At 12:21, 15:21 and 18:21 both lines leave Hustopeče in the same minute.',
  'both as they run, every 480, five and four departures each way: 5 buses instead of 2.'],
 ['574', 'Ladná is typed every 60, 1 bus: the real trips from 15:10 on are exact; Břeclav 12:55 and 14:05 and Ladná 13:15 and 14:28 are 5 to 20 minutes from a slot, and Břeclav 12:10, 19:10 and Ladná 12:35, 19:35 have no real bus. On 574 Rakvice '
  'the first round (Gumotex 12:12, Rakvice 12:56) has a real bus only between Podivín and Rakvice.',
  'Ladná as it runs, every 480, six departures each way, the same 1 bus; Rakvice at the real 12:55 and 15:03, 2 buses instead of 1.'],
 ['671', 'Typed every 120, 1 bus: hospital 16:18 and 18:18 stand for the real 16:20 from Langobardská and the 18:18. The real 12:50 is 30 minutes and the real 15:20 is 60 minutes from a slot; the 15:20 starts at Traktorka, which 671 does not serve '
  '(673 does). Back, the only real bus (Boršov 12:35) is 17 minutes before its slot. Hospital 12:18, 14:18 and Bohuslavice 14:47, 16:47, 18:47 have no real bus.',
  'as they run, every 480, four departures each way (three of those back without a real bus): 2 buses instead of 1.'],
 ['672', 'Typed every 60, 1 bus: hospital 13:35, 14:35 and Bohuslavice 13:05 (the real 13:10 from Boršov), 14:05 and 15:05 are real. The real ČSAD 14:33 to the bus station is 21 minutes after the typed bus there. Hospital 12:35 and from 15:35 on, and '
  'Bohuslavice 12:05 and from 16:05 on, have no real bus.',
  'only the early afternoon, every 480 (hospital 12:35, 13:35, 14:35, Bohuslavice 13:05, 14:05, 15:05), the same 1 bus.'],
 ['673', 'Typed every 90, 1 bus: the five real trips are at most 5 minutes from a slot. The real 13:18 goes round the town the other way (gymnázium 13:26, Zahradní 13:28; the typed 13:19 is at Zahradní at 13:34 and at gymnázium at 13:36). The real '
  '15:50 starts and ends at Langobardská, and the real 17:23 starts at the bus station. Hospital 16:19, 17:49, 19:19 and Traktorka 12:50, 18:50 have no real bus.',
  'as they run, every 480, three departures each way (hospital 16:45 without a real bus), the same 1 bus.'],
 ['940', 'Every real trip leaves at its minute, but two take the other road: the real 15:06 from Hroznová Lhota calls at Malá Vrbka at 15:22 and the typed one goes straight; the real 15:38 from Kuželov goes straight and the typed one goes by Malá '
  'Vrbka, so it is at Hroznová Lhota at 16:04 instead of 15:57. 930 + 940 also leaves Veselí at 19:49 and Kuželov at 20:24, when no bus runs (the midday round repeats after 8 hours).',
  'without the midday round (Veselí 11:49, Kuželov 12:24), the same 1 bus.']]
# the interval lines of 22 Dec 2026, second pass: the facts are read from the last run's schedule.json (real trips more than 10 minutes from a slot, slots with
# no real trip within 10 minutes, 12:00-20:00), the other way is what was typed before with its buses
WAS = {
 '109': (('109 Čejč', '109 Klobouky', '109 Hodonín'), 'as before 22 Dec, every 480: Čejč four and Klobouky five departures each way as they run, 3 + 4 buses, and no line Hodonín – Čejč (2 buses less).'),
 '159': (('159',), 'as before 22 Dec, every 480, four departures each way as they run: 2 buses.'),
 '522': (('522', '522 Šitbořice'), 'as before 22 Dec, 522 every 480, seven departures each way as they run: 5 buses.'),
 '540': (('540', '540 Jednota'), 'every 480 as they run, nine departures each way on two lines: 4 buses instead of 3.'),
 '542': (('542',), 'every 60, Břeclav :14 and Hustopeče :53, where most real buses leave, the same 3 buses: eight departures from Břeclav for eleven real ones.'),
 '550': (('550 Mikulov',), 'only Milovice – Mikulov and back, every 480, two departures each way as they run, the same 1 bus, with a change at Milovice; Zaječí, škola then needs 550 itself to call there.'),
 '570': (('570 Dolní Věstonice',), 'every 480, only the real Gumotex 14:20 and Dolní Věstonice 15:25, the same 1 bus: Milovice then has one bus from Břeclav fewer than really, and Lednice, Nejdek one to Břeclav for three. The Břeclav 14:47 to Mikulov at its own minute: 1 bus more.'),
 '912': (('912',), 'every 120, Hodonín :10 in even hours and Bzenec :13 in odd hours, the same 1 bus: four departures from Hodonín for five real ones.'),
 '931': (('931',), 'every 60, Veselí :19 and Strážnice :37, the same 2 buses: eight departures each way for nine and ten real ones.'),
 '933': (('933',), 'every 480 as they run, six departures each way: 3 buses.'),
 '541': (('541',), 'as before 22 Dec, every 480, five departures each way as they run: 3 buses.'),
 '556': (('556 Lužice',), 'without 556 Lužice, as before 22 Dec: 1 bus less, eight departures each way against ten real ones, and no bus between Lužice and Josefov.'),
 '561': (('561', '561 Gumotex'), 'as before 22 Dec, every 480, eight and four departures each way as they run: 2 + 2 buses.'),
 '572': (('572', '572 Týnec'), 'as before 22 Dec, 572 every 480, eight departures each way as they run: 6 buses.'),
 '585': (('585', '585 Pod Kozím hrádkem'), 'one line every 60 back by Hliniště, the same 2 buses: Mikulov, Pod Kozím hrádkem then has no bus towards the centre.'),
 '642': (('642', '642 Ždánice'), 'as before 22 Dec, every 480, three departures each way on both lines as they run: 2 + 2 buses.'),
 '655': (('655', '655 Násedlovice'), 'as before 22 Dec, every 480, three and four departures each way as they run: 3 + 2 buses.'),
 '660': (('660',), 'as before 22 Dec, every 480, five departures each way as they run: 3 buses.'),
 '662': (('662 Kobylí', '662 Čejč'), 'as before 22 Dec, every 480, three departures each way on both lines as they run: 2 + 2 buses.'),
 '663': (('663', '663 Dubňany'), 'as before 22 Dec, every 480, eight departures each way on both lines as they run: 4 + 4 buses.'),
 '665': (('665',), 'as before 22 Dec, every 480, five departures each way as they run, the same 2 buses.'),
 '666': (('666', '666 Žeravice'), 'as before 22 Dec, 666 every 480, seven departures each way as they run, the same 3 buses.'),
 '901': (('901 autobusové nádraží',), 'as before 22 Dec, every 480: the bus station line twice each way (2 buses) and Na Pískách once each way (1 bus).'),
 '911': (('911',), 'as before 22 Dec, every 480, seven departures each way as they run, the same 5 buses.'),
 '913': (('913', '913 Čejkovice'), 'as before 22 Dec, 913 every 480, seven departures each way as they run, the same 3 buses.'),
 '920': (('920', '920 Lučina'), 'as before 22 Dec, one line every 480 to both in turn, three rounds: 1 bus.'),
 '930': (('930',), 'every 60, Veselí and Vápenky :56, the same 4 buses: one or two buses fewer than really between Veselí and Javorník.'),
 '932': (('932 Suchov',), 'as before 22 Dec, Suchov every 480, three departures each way as they run, the same 1 bus.'),
 '934': (('934', '934 Bzenec'), 'as before 22 Dec, 934 every 480, five departures each way as they run, the same 3 buses.')}
def rows_of(L):
    """every row that runs as line L, on any card: its stops, its interval, its slots at the first stop and its running time"""
    o = []
    for K, x in _S.items():
        if K[0] == '_': continue
        for s in x['sim']:
            prev = None
            for g in s['legs']:
                r = g['real'] if not g['untimed'] else [(m + prev[1]) % s['every'] for m in prev[0]] if prev and len(g['stops']) > 2 else None
                if r is not None and L in g['lines']: o.append((g['stops'], s['every'], r, g['rt']))
                prev = (r, g['rt']) if r is not None else None
    return o
def run_to(L, row, b):
    """minutes from the first stop of a row to its stop b: the commonest real running time on L, or in step with the row"""
    st, _, _, rt = row
    if b == st[0]: return 0
    m = [x['times'][x['S'].index(b, x['S'].index(st[0]) + 1)] - x['times'][x['S'].index(st[0])] for x in T[L] if st[0] in x['S'] and b in x['S'][x['S'].index(st[0]) + 1:]]
    return sorted(m)[len(m) // 2] if m else round(rt * st.index(b) / (len(st) - 1))
def facts(L, names):
    """what the To check list says of an interval line: its real trips with no row from their first stop to their last within 10 minutes, and its slots with no real trip within 10 minutes"""
    if not os.path.exists(_sp): return ''
    hm = lambda x: f'{x // 60}:{x % 60:02d}'; R = rows_of(L); gap = lambda x, y, P: min((x - y) % P, (y - x) % P)
    towns = {x['S'][0].split(', ')[0] for x in T[L]} | {x['S'][-1].split(', ')[0] for x in T[L]}
    nm = lambda s: s.split(', ')[-1] if len(towns) == 1 else s.split(', ')[0]
    ends = lambda S_: (nm(S_[0]), nm(S_[-1])) if nm(S_[0]) != nm(S_[-1]) else (S_[0], ', '.join(S_[-1].split(', ')[1:]))
    head, idle, half, off, NEAR = [], [], [], {}, 1
    for x in sorted(T[L], key=lambda x: x['times'][0]):                                                   # a slot: a row that runs from the trip's first stop to its last
        if not 720 <= x['times'][0] < 1200: continue
        S_ = x['S']; a, z = S_[0], S_[-1]
        d = [min(gap(x['times'][0] - run_to(L, r, a), m, r[1]) for m in r[2]) for r in R if a in r[0] and z in r[0][r[0].index(a) + 1:]]
        if not d or min(d) > 10: off.setdefault(ends(S_), []).append(hm(x['times'][0]))
    for s in _S.get(L, {}).get('sim', []):
        if s['name'] not in names: continue
        head.append(f"{s['name']} every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}"); no_, part_ = [], []
        for g in s['legs']:
            if g['untimed']: continue
            kn = g.get('knot') or {}; st = kn.get('stop') or g['fr']; at = {(m + kn.get('rt', 0)) % s['every'] for m in g['real']}
            dep = [x['times'][x['S'].index(st)] for x in T[L] if st in x['S'] and g['core_to'] in x['S'][x['S'].index(st) + 1:]]
            no = [y for y in range(720, 1200) if y % s['every'] in at and all(abs(x - y) > 10 for x in dep)]
            # a real bus leaves there at that minute the same way, but does not run the whole row
            on = g['stops'][g['stops'].index(st) + 1:]; short = {x['times'][x['S'].index(st)] for x in T[L] if st in x['S'][:-1] and x['S'][x['S'].index(st) + 1] in on}
            part = [y for y in no if any(abs(x - y) <= NEAR for x in short)]; no = [y for y in no if y not in part]
            if no: no_.append(nm(st) + ' ' + ', '.join(hm(y) for y in no))
            if part: part_.append(nm(st) + ' ' + ', '.join(hm(y) for y in part))
        if no_: idle.append(s['name'] + ': ' + '; '.join(no_))
        if part_: half.append(s['name'] + ': ' + '; '.join(part_))
    return ('; '.join(head) + '.' + (' Real trips with no slot within 10 minutes: ' + '; '.join(f'{a} – {b} ' + ', '.join(v) for (a, b), v in off.items()) + '.' if off else ' Every real trip has a slot within 10 minutes.')
            + (' Slots with no real bus: ' + '. '.join(idle) + '.' if idle else '') + (' No real bus the whole way: ' + '. '.join(half) + '.' if half else ''))
HAND = {x[0]: x for x in c['owner_checks']}
for L_, (names_, alt_) in WAS.items():
    f_ = facts(L_, names_)
    if L_ == '542':          # two real buses run on to or from Gumotex; at the bus station both have a slot 5 minutes away
        f_ = f_.replace('Hustopeče – Břeclav 12:43, 13:53', 'Hustopeče – Břeclav 13:53').replace('Břeclav – Hustopeče 13:14, 14:16, ', 'Břeclav – Hustopeče 13:14, ')
    if L_ in HAND: HAND[L_][1] += ' ' + f_; HAND[L_][2] += ' ' + alt_[0].upper() + alt_[1:]
    else: c['owner_checks'].append([L_, f_, alt_])
c['owner_checks'].append(['541, 522 and 660', 'Typed every 60, one bus fewer than the real line in the heavier direction: 541 Hustopeče – Boleradice 8 of 9, 522 Hustopeče – Šitbořice 8 of 9, 660 Kyjov – Dražůvky 9 of 10.',
 'every 45: 1 bus more on each of the three.'])
c['owner_checks'] += [
 ['551, 555, 565 and 566', 'One bus fewer than the real line: 551 Bořetice – Kobylí 9 of 10 (the 12:30 from Velké Pavlovice), 555 Valtice – Lednice 7 of 8 (the 14:42), 565 8 of 9 each way (the 14:12 from the cemetery, back 14:27), '
  '566 from Valtická 8 of 9 (the first real one leaves at 12:00).', '1 bus more on each of the four.'],
 ['531', 'The trip Šakvice 14:06 – Popice and back at 14:16 is not typed; Šakvice has 543 and Popice 531 and 540.', 'a line of its own, every 480: 1 bus more.'],
 ['661', 'Typed as it runs, 2 buses. Násedlovice 15:01 and 16:01 are the ways back of the two buses.', 'Kyjov 15:32 for the real 15:27, Násedlovice 13:01, 14:59 and 16:04: 1 bus.'],
 ['667', 'Typed as it runs, 2 buses, and 667 zpět, 1 bus. The 14:39 of 667 zpět is the bus from Ježov (14:42), which joins at Hýsly.', '667 at 14:28 for the real 14:24: 1 bus instead of 2.'],
 ['174', 'Mikulov 13:07 really turns at Jevišovka and leaves there at 13:48 by Drnholec, škola. Here it runs on to Hrušovany, and the bus back is at Jevišovka at 14:10.',
  'the 13:07 to Jevišovka and the 13:48 back as a line of its own, every 480: 1 bus more.']]
c['owner_checks_note'] = 'no other choice is open'      # every choice here is settled by a rule (exact beats approximate, outstation rate, through always joined, switching only when it saves a bus)
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable; Hodonín and Kyjov town lines from their versions valid 13-31 Dec 2026.'],
 ['in', '001910 Hodonín – Skalica – Veselí nad Moravou and the coach 000446', 'Only their Czech stops are typed.']]
c['unmodelled'] = {
 '000446': 'International coach Jablonec – Praha – Brno – Ukraine: no stop in okres Břeclav or Hodonín (its Czech stops are Jablonec, Mladá Boleslav, Praha and Brno); it is card 446 on the Brno buses sheet.',
 '545': 'MHD Hustopeče: one school trip a day (7:25), nothing in the afternoon.',
 '904': 'Hodonín town line 4: two round trips before 6:00 and after 22:00 (Kapřiska), nothing in the daytime.'}
EX = lambda why, *ss: {s_: why for s_ in ss}
c['coverage_exceptions'] = {
 **EX('A roadside stop of the village on one or two afternoon trips; the village has the line all afternoon.', 'Rakvice, rozcestí 1.0', 'Rakvice, Trkmanský dvůr rozcestí',
      'Pavlov, R.Gajdoše', 'Mikulov, Mušlov', 'Žarošice, Zdravá Voda, osada', 'Svatobořice-Mistřín, železniční stanice'),
 **EX('A school stop served only by school-time trips; the town or village has its lines at the other stops all afternoon.', 'Tvrdonice, MŠ', 'Strážnice, škola', 'Strážnice, ZŠMK',
      'Strážnice, Úprkova', 'Drnholec, škola', 'Bučovice, u školy', 'Rohatec, u školy', 'Lipov, škola', 'Ježov, škola'),
 **EX('In Uherský Ostroh, on three 933 trips in the afternoon (13:16, 14:43, 18:43): on line 956 of the Uherskohradišťsko page.', 'Uherský Ostroh, náměstí', 'Uherský Ostroh, most'),
 **EX('On five 933 trips in the afternoon (at Chaloupky 13:09, 13:26, 13:31, 14:34, 18:34): on line 956 of the Uherskohradišťsko page.', 'Uherský Ostroh, Dyas', 'Veselí nad Moravou, Milokošť', 'Veselí nad Moravou, Břestek', 'Veselí nad Moravou, Chaloupky'),
 **EX('Two trips a day start here (13:03, 14:28); on the To check list (a line would cost 1 bus).', 'Veselí nad Moravou, Hutník u školy'),
 **EX('Coach 000446, moved off this sheet (no stop in the two okresy).', 'Jablonec nad Nisou, autobusové nádraží', 'Mladá Boleslav, autobusová stanice', 'Praha, ÚAN Florenc')}
# Card texts after the 2-minute turns (19 Dec 2026): the bus counts and the same-minute turns the cards named
TXT2 = {
 ('555', '555 Boří Dvůr'): [('The bus turns in the same minute, as in the timetable.', 'The timetable turns the bus at Boří Dvůr in the same minute; with 2 minutes there it takes two buses.')],
 ('563', '563'): [('As it runs.', 'As it runs; the 13:23 leaves the bus station a minute after the 13:10 from FOSFA arrives, so with 2 minutes there it takes three buses.')],
 ('567', '567'): [(' One bus.', ' Two buses: at the bus station the timetable turns the bus in 1 minute; with 2 minutes there one bus is not enough (at Valtická it runs round the turning loop in the same minute).')],
 ('567', None): [('one bus every half hour', 'every half hour')],
}
for (L_, sn_), reps_ in TXT2.items():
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
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)     # no version history on the page (kb/rules/sheet-wording.md)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

"""The line designs of the Brno-venkov sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 (18 Dec 2026, timetable of Tue 15 Dec 2026), the same way as Svitavsko and Pardubicko;
the reasoning is in method-check-2026-12-18.md.
Simplified on 22 Dec 2026 (one line for each pair of ends, two rows; plain intervals where 4 or more trips run each way; no one-bus strings): 105, 153, 163, 311, 312, 333, 402, 401, 423, 420, 421, 411, 501, 511, 528, 151, 304, 321 + 320, 331, 332,
335, 336, 340, 350 and 701; real trips against typed ones in method-check-2026-12-22.md. Thin places corrected the same day (303 Hvozdec, 430, 510, 165, 509 Modřice, 612 Jalovisko; new 504 Ledce and 520 Vranovice): the section of that name there. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
Through buses (passengers stay on): IDS JMK GTFS block_id of 28 Sep 2026, used only where both trips run the same on 15 Dec (the
15 Dec export has no trips.txt). The JDF Navaznosti rows of IDS JMK name no partner trip (they are timed connections), so they are no
evidence of a run-on. Edit and rerun scripts/run.py."""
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
    """one real trip of the line: by number, or 'lic/number' (the licence's last three or all six digits)"""
    L = L or CUR
    if isinstance(sp, str) and '/' in sp:
        lc, n = sp.split('/'); hit = [t for t in T[L] if t['lic'].endswith(lc) and t['sp'] == int(n)]
    else: hit = [t for t in T[L] if t['sp'] == int(sp)]
    assert len(hit) == 1, f'{L} trip {sp}: {len(hit)} trips'
    return hit[0]
def path(sp, L=None): return trip(sp, L)['S']
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        t = trip(sp); i = t['S'].index(d['fr']); j = t['S'].index(d['to'], i + 1)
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
def one(fr, to, at, L=None, **k):
    """one real trip as a leg (an every-480 line typed as one bus runs it): the trip of line L (default this line) that leaves fr at the
    minute `at` and later calls at to; its stops and running time fr -> to"""
    global CUR
    me, CUR = CUR, L or CUR
    try:
        f, o = S(fr), S(to); m = lib.tmin(at)
        hit = [t for t in T[CUR] if f in t['S'] and t['times'][t['S'].index(f)] == m and o in t['S'][t['S'].index(f) + 1:]]
        if len(hit) > 1: hit = [t for t in hit if t['S'][0] == f]            # two trips pass fr at that minute: the one that starts there
        assert len(hit) == 1, f'{CUR} {fr} {at} -> {to}: {len(hit)} trips'
        t = hit[0]; sp = t['sp'] if sum(1 for x in T[CUR] if x['sp'] == t['sp']) == 1 else t['lic'] + '/' + str(t['sp'])
        d = leg(fr, to, at, sp=sp, **k)
        if CUR != me: d['lines'] = [CUR]
        return d
    finally: CUR = me
def empty(fr, to, rt, note):
    """a run without passengers back to where the next real trip starts; no stops on the way"""
    return dict(fr=fr, to=to, untimed=True, stops=[fr, to], rt=rt, note=note)
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
def line(L, core, note, *sims, anchor=None, listed=None):
    LINES[L] = dict(core=[S(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}), **({'listed': listed} if listed else {}))

BOH, ZOO, VES = 'Brno, Nemocnice Bohunice', 'Brno, Zoologická zahrada', 'Troubsko, Veselka'
RAD, OLY, ORE = 'Radostice, kostel', 'Modřice, Olympia', 'Ořechov, Jeřábkova'
ZAS, IVA, VB = 'Zastávka, železniční stanice', 'Ivančice, náměstí', 'Velká Bíteš, náměstí'

# ------------------------------------------------------------------------------------------------ Brno, Nemocnice Bohunice: south-west
CUR = '161'
line(CUR, [ZOO, 'Popůvky, náves', VES, BOH],
 'Hourly Zoologická zahrada – Žebětín – Popůvky – Troubsko – Bohunice: Zoologická zahrada :51 (12:51 to 18:51), Bohunice :47 (13:47 to 17:47). From 14:07 to 18:07 one bus an hour goes from Bohunice only to Popůvky and Troubsko, Veselka and runs on there as 402 back to Bohunice (:23): that is the line 161 + 402. Off the pattern: Bohunice 13:17 (the bus of the 12:21 from Zoologická zahrada; it ends there), 12:17, and the evening 18:27 and 19:27 (the 18:47 slot stands for the 18:27, 20 minutes late); Zoologická zahrada 12:21. Approximate: the 161 + 402 slot 19:07 from Bohunice has no real trip to Troubsko, Veselka; the real 19:07 from Bohunice goes to Veverské Knínice as 402, and is on the card of 402.',
 sim('161', 60, 'Zoologická zahrada – Bohunice, 32 minutes, at :51; back 33 minutes at :47. Typed for 13:30-18:30; the 18:47 from Bohunice stands for the real 18:27 (20 minutes late). Two buses.',
     leg(ZOO, BOH, '15:51'), leg(BOH, ZOO, '15:47'), window=['13:30', '18:30']),
 sim('161 + 402', 60, 'Bohunice – Popůvky – Troubsko, Veselka as 161 at :07, on as 402 back to Bohunice through Troubsko, Kovopodnik at :23: the same bus, passengers stay on (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec). It runs 14:07 to 18:23; the repeats outside have no real trip. One bus.',
     leg(BOH, VES, '15:07', notvia=[ZOO]), leg8('402', VES, BOH, '15:23', starts=True), window=['14:00', '18:30']))

CUR = '402'; VK = 'Veverské Knínice, horní konec'
line(CUR, [BOH, VES, 'Říčany', VK],
 'Bohunice – Troubsko – Popůvky – Omice – Ostrovačice – Říčany – Veverské Knínice, a bus every 30 minutes out of Bohunice in the afternoon, in turn to Veverské Knínice (:02) and only to Říčany (:32); the 13:32 and 17:32 also go to Veverské Knínice. Back it is less regular, 5 buses from Veverské Knínice and 4 from Říčany. The Troubsko, Veselka trips (:23) are the way back of 161 + 402. Simplified: one line every 60 to each end; before 22 Dec this was three lines, one per bus, with 4 to 8 rows.',
 sim('402', 60, 'Every 60, 2 buses: Bohunice :02 – Omice, Kývalka – Veverské Knínice, horní konec, 34 minutes; back :17 by the Automotodrom and the Masarykův okruh, the road of the 15:17, 41 minutes.',
     leg(BOH, VK, '15:02', sp=49, lay=2), leg(VK, BOH, '15:17', sp=38, lay=2), window=['14:00', '17:30']),
 sim('402 Říčany', 60, 'Every 60, 1 bus: Bohunice :32 – Automotodrom – Říčany, 23 minutes; back :58 by Omice, Kývalka, 21 minutes.',
     leg(BOH, 'Říčany', '15:32', sp=39, notvia=[VK], lay=2), leg('Říčany', BOH, '14:58', sp=36, starts=True, lay=2), window=['14:30', '19:00']))

CUR = '403'; LAB, OMI = 'Brno, Labská', 'Omice, samoobsluha'
line(CUR, [LAB, 'Ostopovice, smyčka', 'Troubsko, obecní úřad', OMI],
 'Hourly Labská – Ostopovice – Troubsko – Omice: Labská :42 (14:42 to 18:42), Omice :11 (15:11 to 18:11). Line 407 of the September timetable is now part of 403. Off the pattern: the 13:52 / 14:21 round (a second bus; the 13:42 and 14:11 slots stand for it, 10 minutes off), Omice 12:41 and the evening 19:55 / 20:21. The short trips Troubsko – Popůvky – Omice (13:14, 13:59) and Troubsko – Popůvky (14:49) are off the pattern; their stops are on 161, 402 and 405.',
 sim('403', 60, 'Labská – Omice, 26 minutes, at :42; back 25 minutes at :11. Typed for 14:30-19:00. One bus; it turns at Omice in 3 minutes as the real one does.',
     leg(LAB, OMI, '15:42'), leg(OMI, LAB, '16:11'), window=['14:30', '19:00']), anchor='16:00')

CUR = '404'
line(CUR, [BOH, 'Troubsko, obecní úřad', 'Střelice, nákup', RAD],
 'Hourly Bohunice – Troubsko – Střelice – Radostice: Bohunice :24 (13:24 to 18:24), Radostice :29 (14:29 to 17:29). The same buses run on at Radostice as 510 to Modřice and come back as 510 (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec: 404 :24 on as 510 :00, 510 :47 on as 404 :29), so 404 and 510 are one line, every hour. The first and last rounds are not whole: the 13:24 and 17:24 / 18:24 from Bohunice run on as 510 at 14:00 and 18:00 / 19:00, but the 510 trips at :47 that would bring them back run only to Ořechov at 12:47 and 17:47, so the 13:29 and 18:29 from Radostice and the 18:47 from Modřice to Radostice in the game have no real trip. Off the pattern: 12:34 from Bohunice (on as 510 13:00), Radostice 12:59. The short trips Střelice – Troubsko (13:08, 13:53, 14:43) and the 12:04 to Střelice are off the pattern.',
 sim('404 + 510', 60, 'Bohunice – Radostice as 404 at :24, on as 510 to Modřice, Olympia at :00, back as 510 at :47 to Radostice and on as 404 to Bohunice at :29. The bus stays at Radostice 11 minutes on the way out and leaves at once on the way back, as the real one does. Typed for 14:00-17:30 (every slot a real trip); the 13:29 and 18:29 from Radostice and the 17:47 from Modřice to Radostice (the real one ends at Ořechov) are repeats with no real trip. Three buses.',
     leg(BOH, RAD, '15:24'), leg8('510', RAD, OLY, '16:00'), leg8('510', OLY, RAD, '16:47'), leg(RAD, BOH, '17:29', lay=0), window=['14:00', '17:30']))

CUR = '510'
line(CUR, [OLY, 'Modřice, železniční stanice', ORE, RAD],
 'Modřice – Želešice – Hajany – Ořechov – Silůvky – Prštice – Radostice, two buses an hour. Modřice :47 and Radostice :00 run through with 404 (on the card of 404). The other bus leaves Modřice, Olympia at :17 every hour (12:17 to 19:17) to Ořechov, and on to Radostice at 12:17 to 15:17 and 18:17; it comes back past Ořechov at :41 (13:41 and 16:41 from Ořechov, 14:41 and 15:41 from Radostice 14:30 and 15:30). In the game every bus of this line runs to Radostice, so Silůvky, Prštice and Radostice have a bus every 30 minutes together with 404 + 510; the real 16:17, 17:17 and 19:17 from Modřice end at Ořechov, and the real 13:41 and 16:41 start there. Off the pattern: Ořechov 12:11 and 14:21 (to Modřice, železniční stanice), Modřice 12:47 and 17:47 to Ořechov. Past Ořechov to Modřice the 12:41, 17:41, 18:41 and 19:41 have no real trip.',
 sim('510', 60, 'Modřice, Olympia – Ořechov – Silůvky – Prštice – Radostice, 42 minutes, at :17; back from Radostice at :30, past Ořechov, Jeřábkova at :41, 40 minutes. Typed for 13:00-17:00. Two buses.',
     leg(OLY, RAD, '15:17', core_to=ORE, sp=19, lay=2), leg(RAD, OLY, knot=ORE, knot_at=['15:41'], knot_rt=11, sp=20, lay=2), window=['13:00', '17:00']))

CUR = '405'
line(CUR, [BOH, VES, 'Rosice, Kamínky', ZAS],
 'Bohunice – Troubsko – Omice – Rosice – Tetčice – Zastávka, every 30 minutes from Bohunice (:12 and :42, 13:42 to 19:42) and from Zastávka (:17 and :47) from 14:47 to 16:47; before and after, Zastávka has only the :47 (12:47 to 19:47). In the game the line runs every 30 both ways all day, so the :17 from Zastávka at 13:17, 14:17, 17:17, 18:17 and 19:17 have no real trip, and the :12 from Bohunice at 13:12 none (the extra buses out of Brno end at Zastávka or go on as other lines there). One real bus runs both 405 and 430; joined the two lines need as many buses as apart, so they stay apart.',
 sim('405', 30, 'Bohunice – Zastávka, železniční stanice, 27 minutes, at :12 and :42; back 28 minutes at :17 and :47. Typed for 14:30-17:00, where both ends run every 30. Three buses.',
     leg(BOH, ZAS, '15:12'), leg(ZAS, BOH, '15:17'), window=['14:30', '17:00']), anchor='15:30')

CUR = '406'
line(CUR, [BOH, 'Rosice, Husova', 'Oslavany, autobusová stanice', IVA],
 'Bohunice – Rosice – Tetčice – Oslavany – Ivančice, every 15 minutes from Bohunice in the afternoon (:14 :29 :44 :59) and from Ivančice from 15:00 to 16:45 (:00 :15 :30 :45; every 30 before and after). Every 30 all afternoon (Bohunice :29 :59 from 12:59, Ivančice :15 :45 from 13:45 to 18:15) is one line; the extra buses are a second line typed at their real minutes. Off the pattern: the extra 14:44, 16:14 and 16:44 from Bohunice (those buses stay at Ivančice or go on as 431 and 153). In the game the Ivančice 13:15 and 18:45 of the every-30 line have no real trip (12:45 and 13:45 hourly before). The 12:19 from Bohunice runs on at Ivančice as 432 to Moravský Krumlov (12:58; through bus, IDS JMK block). That 406 trip is no slot of this line (its 12:29 repeat is 10 minutes off), so it is a line of its own, 406 12:19 (in the game the bus runs back empty); the 432 trip is typed on the Znojemsko sheet. Four morning trips skip Oslavany by Ivančice, škola.',
 sim('406', 30, 'Bohunice – Ivančice, 38 minutes, at :29 and :59; back 39 minutes at :15 and :45. Typed for 13:30-18:30; the 13:15 and 18:45 from Ivančice are repeats with no real trip. Three buses.',
     leg(BOH, IVA, '15:29'), leg(IVA, BOH, '15:15'), window=['13:30', '18:30']),
 sim('406 extra', 480, 'The extra buses: Bohunice 14:14, 15:14 and 15:44 to Ivančice; back 15:00, 16:00 and 16:30. Two buses: one runs 14:14, 15:00, 15:44, 16:30, the other 15:14, 16:00.',
     leg(BOH, IVA, ['14:14', '15:14', '15:44']), leg(IVA, BOH, ['15:00', '16:00', '16:30']), window=['14:00', '17:00']),
 sim('406 12:19', 480, 'Bohunice 12:19 to Ivančice, 38 minutes; the real bus runs on as 432 to Moravský Krumlov (Znojemsko sheet), in the game everyone gets off and the bus runs back to Bohunice empty. One bus.',
     one(BOH, IVA, '12:19'), empty(IVA, BOH, 38, 'empty to Bohunice, no stops, 38 minutes as the trip'), window=['12:00', '13:40']), anchor='15:30')

CUR = '401'
line(CUR, [BOH, 'Říčany', 'Domašov', VB],
 'Hourly Bohunice – Ostrovačice – Říčany – Domašov – Velká Bíteš: Bohunice :42 (12:42 to 19:42; the 13:42 skips Lesní Hluboké), Velká Bíteš :34 (11:34 to 17:34 and 19:34). Approximate: the 18:34 from Velká Bíteš has no real trip (the bus waits for the 19:34). From 14:12 to 18:12 a second bus an hour goes from Bohunice (:12), the 14:12 to Velká Bíteš, the others to Domašov, and from 13:15 to 16:15 one from Javůrek to Bohunice (:15): the 15:12, 16:12, 14:15 and 15:15 are on the card of 423 (423 + 401), the others are the line 401 Javůrek here. Simplified: 401 Javůrek is a line of its own, two rows; before 22 Dec the 16:15 and 17:12 were part of a one-bus line of 423 with 6 rows, and the 13:15, 14:12 and 18:12 had no line.',
 sim('401', 60, 'Bohunice – Velká Bíteš, náměstí, 39 minutes each way, Bohunice :42, Velká Bíteš :34. Typed for 12:30-20:00; the 18:34 from Velká Bíteš has no real trip. Two buses.',
     leg(BOH, VB, '15:42', notvia=['Javůrek']), leg(VB, BOH, '16:34', notvia=['Javůrek']), window=['12:30', '20:00']),
 sim('401 Javůrek', 480, '1 bus: Bohunice – Javůrek, 27 minutes, at 14:12, 17:12 and 18:12 (the real 17:12 and 18:12 end at Domašov, 3 minutes before Javůrek, the 14:12 goes on from there to Velká Bíteš); back 28 minutes at 13:15, 16:15 and 17:41 (the 17:41 only brings the bus back for the 18:12).',
     leg(BOH, 'Javůrek', ['14:12', '17:12', '18:12'], core_to='Domašov', notvia=['Lesní Hluboké'], stops=path(55) + ['Domašov, u hřbitova', 'Javůrek'], rt=27, lay=2), leg('Javůrek', BOH, ['13:15', '16:15', '17:41'], sp=54, lay=2), window=['13:00', '19:00']))

CUR = '423'; DOM, JAV, MOH, KAM, TET = 'Domašov', 'Javůrek', 'Mohelno', 'Rosice, Kamínky', 'Tetčice, železniční stanice'; NVS = 'Nová Ves, škola'
line(CUR, [JAV, DOM, KAM, TET, IVA, 'Oslavany, autobusová stanice', MOH],
 'Javůrek – Domašov – Litostrov – Rosice – Tetčice – Ivančice – Oslavany – Mohelno, with many short trips. About hourly Rosice, Kamínky – Mohelno (12:07 to 19:05) and Mohelno – Javůrek (12:39 to 17:39), and between Domašov, Rosice and Tetčice. The 16:05 and 17:05 from Rosice, Kamínky are the 401 buses from Bohunice 15:12 and 16:12 (passengers stay on), so they are the line 423 + 401; the 13:55 from Ostrovačice as 401 runs on at Domašov to Litostrov. A school trip runs from Ivančice to Nová Ves and back. The other short trips, to Ivančice and Oslavany, run on the road of the long line. Simplified: the whole line and the short one to Tetčice, each every 90 with two rows; before 22 Dec these were three lines, one per bus, with 4 to 6 rows, and 401 + 423 Litostrov had 8 rows.',
 sim('423 + 401', 480, 'Two buses: Mohelno 12:39 and 13:39 to Javůrek, on as 401 to Bohunice 14:15 and 15:15, back as 401 to Domašov 15:12 and 16:12 and on as 423 (passengers stay on; IDS JMK vehicle blocks) through Rosice, Kamínky (16:05, 17:05) and Ivančice to Mohelno, where they wait for the next 12:39 and 13:39.',
     leg8('401', BOH, DOM, ['15:12', '16:12'], notvia=['Přibyslavice']), leg(DOM, MOH, ['15:39', '16:39']), leg(MOH, JAV, ['12:39', '13:39']), leg8('401', JAV, BOH, ['14:15', '15:15'], starts=True), window=['12:30', '18:30']),
 sim('423', 90, 'Every 90, 3 buses: Javůrek 13:05, 14:35 and so on – Rosice, Kamínky (13:35, 15:05) – Ivančice – Mohelno, 97 minutes; back 14:14, 15:44 and so on, 90 minutes.',
     leg(JAV, MOH, knot=KAM, knot_at=['13:35'], knot_rt=30, sp='728423/1', lay=2), leg(MOH, JAV, '14:14', sp=238, lay=2), window=['12:00', '20:00']),
 sim('423 Tetčice', 90, 'Every 90, 1 bus: Javůrek 13:41, 15:11 and so on – Domašov – Rosice – Tetčice, železniční stanice, 31 minutes; back 14:14, 15:44 and so on, 27 minutes.',
     leg(JAV, TET, knot=DOM, knot_at=['15:14'], knot_rt=3, sp=237, notvia=['Neslovice'], lay=2), leg(TET, JAV, '14:14', core_to=KAM, starts=True, sp=238, lay=2), window=['12:00', '20:00']),
 sim('423 Nová Ves', 480, '1 bus, on school days: Ivančice, náměstí 14:07 – Oslavany – Nová Ves, škola, 13 minutes; back 14:22, 14 minutes.',
     leg(IVA, NVS, '14:07', sp=155, starts=True, lay=2), leg(NVS, IVA, '14:22', sp=156, starts=True, lay=2), window=['14:00', '14:40']),
 sim('401 + 423 Litostrov', 480, 'Ostrovačice 13:55 – Říčany – Domašov as 401, on at 14:14 as 423 to Litostrov (passengers stay on; IDS JMK vehicle block), back 14:30 to Domašov, where everyone gets off and the bus runs back to Ostrovačice empty (11 minutes, as the trip out). One bus.',
     leg8('401', 'Ostrovačice, náměstí', DOM, '13:55', starts=True), one(DOM, 'Litostrov', '14:14'), one('Litostrov', DOM, '14:30'),
     empty(DOM, 'Ostrovačice, náměstí Viléma Mrštíka', 11, 'empty to Ostrovačice, no stops, 11 minutes as the trip out'), window=['13:30', '15:00']), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Ústřední hřbitov, Zastávka, Ivančice
CUR = '501'; UH, NEB = 'Brno, Ústřední hřbitov', 'Nebovidy, dolní konec'
line(CUR, [UH, 'Brno, Ořechovská', NEB, ORE],
 'Ústřední hřbitov – Moravany – Nebovidy – Ořechov. Hourly to Ořechov (Ústřední hřbitov :37 13:37 to 16:37, then 17:42 and 18:42; Ořechov :17 13:17 to 16:17 and 19:17, with 17:27 and 18:07 in between), and in the afternoon two buses an hour to Nebovidy (Ústřední hřbitov :52 and :07 or :17, Nebovidy :04 and :44 or :54). Approximate (named): Ústřední hřbitov 17:37 and 18:37 stand for the 17:42 and 18:42 (5 minutes), Ořechov 17:17 and 18:17 for the 17:27 and 18:07 (10 minutes). Off also Ústřední hřbitov 12:12, Ořechov 12:22 and Ořechov 15:42 to Nebovidy. Simplified: Nebovidy every 30; before 22 Dec it was every 60, 8 of the 11 to 12 trips.',
 sim('501', 60, 'Ústřední hřbitov – Ořechov, Jeřábkova, 20 minutes, at :37; back 28 minutes at :17. Typed for 13:00-17:00; after it the real trips are 5 to 10 minutes off (named). Two buses.',
     leg(UH, ORE, '15:37'), leg(ORE, UH, '15:17'), window=['13:00', '17:00']),
 sim('501 Nebovidy', 30, 'Every 30, 1 bus: Ústřední hřbitov :22 and :52 – Nebovidy, dolní konec, 10 minutes; back :04 and :34, 16 minutes.',
     leg(UH, NEB, '15:52', notvia=[ORE], lay=2), leg(NEB, UH, '16:04', notvia=[ORE], lay=2), window=['13:45', '17:30']), anchor='15:30')

CUR = '502'; OST = 'Ostopovice, smyčka'
line(CUR, [UH, OST, BOH],
 'Ústřední hřbitov – Moravany – Ostopovice – Bohunice, hourly: Ústřední hřbitov :22 (13:22 to 18:22), Bohunice :03 (13:03 to 17:03; the 18:03 slot stands for the 18:13, 10 minutes late). Between Bohunice and Ostopovice a second bus an hour, 14:23 to 17:23 out and 14:56 to 17:56 back (the 16:56 slot stands for the 16:51). Off the pattern: Ústřední hřbitov 11:42, Bohunice 12:23, and the evening Bohunice 19:13 / Ostopovice 19:26.',
 sim('502', 60, 'Ústřední hřbitov – Ostopovice – Bohunice, 23 minutes, at :22; back 27 minutes, through Kosmonautů, at :03. Typed for 13:00-19:00. Two buses.',
     leg(UH, BOH, '15:22'), leg(BOH, UH, '15:03'), window=['13:00', '19:00']),
 sim('502 Ostopovice', 60, 'Bohunice – Ostopovice, smyčka, 10 minutes, at :23; back 9 minutes, by Valašská, at :56. It runs 14:23 to 17:56; the repeats outside have no real trip. One bus.',
     leg(BOH, OST, '15:23', notvia=[UH]), leg(OST, BOH, '15:56', notvia=[UH]), window=['14:00', '18:00']))

CUR = '421'; LUK = 'Lukovany, točna'
line(CUR, [ZAS, 'Zbýšov, městský úřad', LUK],
 'Zastávka – Babice – Zbýšov – Zakřany – Lukovany, 9 to 10 buses each way in the afternoon: Zastávka 12:19, 13:19, 14:19, 14:49, 15:19, 15:49, 16:49, 17:49, 18:49 and 19:19, Lukovany 12:15, 13:15, 14:15, 14:45, 15:15, 16:15, 16:45, 18:15 and 19:15. Out of Zastávka the bus goes round by Zbýšov, městský úřad. The 18:49 runs only to Zbýšov and comes back at 19:03. Simplified: every 30, so that every real bus has its minute; before 22 Dec it was every 480 with 4 of the 10 trips.',
 sim('421', 30, 'Every 30, 2 buses: Zastávka, železniční stanice :19 and :49 – Zbýšov, městský úřad – Lukovany, točna, 23 minutes; back :15 and :45, 22 minutes.',
     leg(ZAS, LUK, '15:19', stops_via=['Zbýšov, městský úřad'], lay=2), leg(LUK, ZAS, '15:15', lay=2), window=['14:00', '17:00']), anchor='15:30')

CUR = '422'; HL = 'Hlína'
line(CUR, [ZAS, 'Neslovice', HL], 'Hourly Zastávka – Babice – Neslovice – Hlína: Zastávka :19 (12:19 to 16:19, 18:19), Hlína :47 (12:47 to 15:47). After 16:00 it thins: Zastávka 18:19, Hlína 17:09 and 19:09. In the game the line stays hourly: the 17:19 from Zastávka and the 16:47 and 17:47 from Hlína have no real trip, and the 18:47 stands for the 19:09 (22 minutes); the 17:09 from Hlína is off the pattern.',
 sim('422', 60, 'Zastávka – Hlína, 25 minutes, at :19; back 20 minutes at :47. Typed for 12:00-16:30. One bus.',
     leg(ZAS, HL, '14:19'), leg(HL, ZAS, '14:47'), window=['12:00', '16:30']), anchor='14:30')

CUR = '420'; STA, ZZ, VBP, STR1 = 'Stanoviště', 'Zálesná Zhoř', 'Velká Bíteš, PBS', 'Stanoviště, rozcestí 1.0'
line(CUR, [ZAS, 'Zbraslav', STA, ZZ, VBP],
 'Zastávka – Příbram na Moravě – Zbraslav – Újezd u Rosic – Stanoviště – Zálesná Zhoř – Velká Bíteš, about hourly from Zastávka, to a different end each time: Velká Bíteš (12:49 by Příbram, 15:19 straight), Stanoviště (14:19, 16:19, 18:19), Zálesná Zhoř (17:19, 19:19) and Zbraslav (13:31, 15:19). Simplified: the bus to Velká Bíteš with its four real trips, and Zálesná Zhoř every 90, which also stands for the trips to Zbraslav and the 14:19; before 22 Dec 420 Velká Bíteš was one bus with 6 rows, and those trips had no line.',
 sim('420 Velká Bíteš', 480, '1 bus, four rows, each trip on its real road: Zastávka 12:49 by Příbram – Zbraslav – Stanoviště – Zálesná Zhoř – Velká Bíteš, PBS, 64 minutes; back 14:16 by Příbram, 52 minutes; 15:19 straight past Příbram, 56 minutes; back 16:23 straight, 44 minutes.',
     leg(ZAS, VBP, '12:49', sp=9, lay=2), leg(VBP, ZAS, '14:16', sp=14, lay=2), leg(ZAS, VBP, '15:19', sp=15, lay=2), leg(VBP, ZAS, '16:23', sp=20, lay=2), window=['12:30', '17:30']),
 sim('420 Zálesná Zhoř', 90, 'Every 90, 1 bus: Zastávka 14:19, 15:49 and so on – Příbram – Zbraslav – Hluboké – Stanoviště – Zálesná Zhoř, 44 minutes; back 15:05, 16:35 and so on by Stanoviště, Zbraslav and Příbram, 40 minutes.',
     leg(ZAS, ZZ, '14:19', core_to=STR1, notvia=[VBP], sp='728420/7', lay=2), leg(ZZ, ZAS, knot=STR1, knot_at=['15:10'], knot_rt=5, notvia=[VBP], stops=path(24)[:path(24).index(STR1)] + path(14)[path(14).index(STR1):], rt=40, lay=2), window=['12:00', '20:00']),
 sim('420 Stanoviště', 480, 'Zastávka – Zbraslav – Hluboké – Stanoviště, 37 minutes, at 16:19 and 18:19 (the 14:19 turns at the Stanoviště road junction a minute later; 420 Zálesná Zhoř runs it); back from Stanoviště 17:12 and 19:04 (the 19:04 round by Příbram na Moravě, Jednota and Brodek). One bus.',
     leg(ZAS, STA, ['16:19', '18:19'], notvia=[ZZ, VBP], stops_via=['Hluboké']), leg(STA, ZAS, ['17:12', '19:04'], notvia=[ZZ, VBP]), window=['16:00', '19:30']), anchor='17:00')

CUR = '430'
line(CUR, [ZAS, 'Rapotice, železniční stanice', 'Oslavany, autobusová stanice', IVA],
 'Hourly Zastávka – Rapotice – Sudice – Ketkovice – Oslavany – Ivančice: Zastávka :19 (12:19 to 17:19 and 19:19; the 16:19 and 19:19 end at Oslavany), Ivančice :49 (15:49, 16:49, 18:49) and before that :41 (12:41, 13:41, 14:41, by Sudice; the 13:41 also by Lesní Jakubov). Approximate (named): the 12:49, 13:49 and 14:49 from Ivančice stand for the :41 (8 minutes). In the game every bus back goes through Sudice, 6 minutes longer than the real :49 buses, and so stops at Rapotice, škola before the railway station, not after it; the 17:49 from Ivančice and the 18:19 from Zastávka have no real trip. One real bus also runs 405 the same day (card of 405).',
 sim('430', 60, 'Zastávka – Ivančice, 54 minutes, at :19; back 54 minutes at :49 through Sudice, as the real 12:41 and 14:41. Typed for 13:00-17:30. Three buses.',
     leg(ZAS, IVA, '15:19', core_to='Oslavany, autobusová stanice'), leg(IVA, ZAS, '15:49', sp=17, lay=2), window=['13:00', '17:30']), anchor='16:00')

CUR = '431'; HRU = 'Ivančice, Hrubšice'
line(CUR, [IVA, HRU], 'Hourly town line Ivančice, náměstí – Alexovice – Řeznovice – Hrubšice: náměstí :45 (11:45 to 17:45, 19:45), Hrubšice :00 (12:00 to 18:00, 20:00). Approximate (named): the 13:00 from Hrubšice stands for the 13:10; the 18:45 from náměstí and the 19:00 from Hrubšice have no real trip.',
 sim('431', 60, 'Ivančice, náměstí – Hrubšice, 12 minutes, at :45; back 15 minutes at :00. Typed for 11:30-18:30. One bus.',
     leg(IVA, HRU, '15:45'), leg(HRU, IVA, '16:00'), window=['11:30', '18:30']))

CUR = '411'; SV, DEB, VBS = 'Svatoslav, obecní úřad', 'Deblín, Pod cihelnou', 'Velká Bíteš, PBS'; PAN = 'Velká Bíteš, Pánov, rozcestí'
line(CUR, [SV, 'Deblín, obecní úřad', DEB, 'Přibyslavice', 'Velká Bíteš, náměstí'],
 'A shuttle Svatoslav – Deblín, about hourly at uneven minutes (Svatoslav 12:43 to 19:58, Deblín 13:01 to 19:01), and three trips to and three from Velká Bíteš: 12:50 to Svatoslav and back 13:15; 14:11 from PBS through Svatoslav and Křoví to Deblín (one bus, passengers stay on: the timetable writes it as three trips); 17:01 from Deblín by Křoví and 17:52 by Přibyslavice to Velká Bíteš; 18:22 back to Deblín. Simplified: the shuttle every 60 and the trips to Velká Bíteš on two lines, each trip on its real road; before 22 Dec this was three lines, one per bus, with up to 10 rows.',
 sim('411', 60, 'Every 60, 1 bus: Svatoslav, obecní úřad :43 – Deblín, Pod cihelnou, 8 minutes; back :01, 9 minutes.',
     leg(SV, DEB, '15:43', notvia=['Přibyslavice', 'Křoví, II', VB], lay=2), leg(DEB, SV, '16:01', notvia=['Přibyslavice', VB], lay=2), window=['12:30', '19:30']),
 sim('411 Velká Bíteš', 480, '1 bus, four rows: Velká Bíteš, PBS 12:46 (náměstí 12:52) – Přibyslavice – Svatoslav, 27 minutes; back 13:15, 27 minutes; PBS 14:11 – Svatoslav – Křoví, II – Deblín, Pod cihelnou, 50 minutes, passengers stay on; back 17:51 by Svatoslav and Přibyslavice, 36 minutes.',
     leg(VBS, SV, knot=VB, knot_at=['12:52'], knot_rt=6, sp=72, lay=2), leg(SV, VBS, '13:15', core_to=VB, notvia=[PAN], sp=71, lay=2),
     leg(VBS, DEB, knot=VB, knot_at=['14:17'], knot_rt=6, core_to=SV, stops=path(72) + path(73)[1:] + path(74)[1:], rt=50, lay=2),
     leg(DEB, VBS, knot=SV, knot_at=['18:00'], knot_rt=9, core_to=VB, notvia=[PAN], stops=[DEB] + path(7)[:path(7).index(SV)] + path(71), rt=36, lay=2), window=['12:30', '18:30']),
 sim('411 Křoví', 480, '1 bus: Deblín, Pod cihelnou 17:01 – Svatoslav – Křoví – Velká Bíteš, náměstí, 22 minutes; back 18:22 by Přibyslavice and Svatoslav, 29 minutes.',
     leg(DEB, VB, '17:01', sp=81, lay=2), leg(VB, DEB, '18:22', sp=8, lay=2), window=['17:00', '19:00']))

CUR = '163'; TIS = 'Tišnov, železniční stanice'
line(CUR, [TIS, 'Dolní Loučky, škola', 'Níhov', VB],
 'Tišnov – Předklášteří – Dolní Loučky – Kuřimské Jestřabí – Níhov – Lubné – Křižínkov – Velká Bíteš, hourly out of Tišnov at :08 (13:08 to 18:08; the 17:08 ends at Křižínkov); back from Velká Bíteš 12:53, 14:25, 15:30, 16:30 and 18:25 (to Níhov only). Simplified: every 60 with two rows; before 22 Dec it was every 480 with 4 of the 6 trips.',
 sim('163', 60, 'Every 60, 3 buses: Tišnov, železniční stanice :08 – Lubné – Velká Bíteš, náměstí, 72 minutes; back :30 by Lubné, the road of the 12:53, 58 minutes.',
     leg(TIS, VB, '15:08', core_to='Křižínkov', stops_via=['Lubné'], lay=2), leg(VB, TIS, '15:30', core_to='Níhov', sp=16, lay=2), window=['13:00', '18:35']), anchor='15:30')

CUR = '153'; VVB = 'Veverská Bítýška, náměstí'
line(CUR, [IVA, 'Oslavany, Padochov, závod', ZAS, 'Říčany', VVB, TIS],
 'Ivančice – Oslavany – Zbýšov – Zastávka – Rosice – Říčany – Veverské Knínice – Veverská Bítýška – Chudčice – Sentice – Hradčany – Tišnov. Out of Ivančice every hour at :00, from 12:00 to 16:00 to Tišnov, later to Zastávka or Říčany, and 14:30 to Říčany; past Zastávka back to Ivančice every hour at :19, from Tišnov 13:16, 14:06 and 15:16 and from Říčany 13:30 and 15:30. The 17:51 from Tišnov runs to Veverská Bítýška and comes back at 18:14. The Tišnov – Čebín trips (12:46, 13:46) run on at Čebín as 321 to Skalička; those 321 trips are slots of the 321 + 320 circuit, so the Tišnov – Čebín trips are a line of their own, 153 Čebín (in the game the bus runs back to Tišnov empty). Simplified: the whole line every 60 with two rows, and the half-hour trips Ivančice – Říčany; before 22 Dec these were two lines every 480 with 4 of the 10 trips.',
 sim('153', 60, 'Every 60, 4 buses: Ivančice, náměstí :00 – Zastávka – Říčany – Veverské Knínice – Veverská Bítýška – Tišnov, železniční stanice, 111 minutes; back :06 the same way (Zastávka :19), 108 minutes.',
     leg(IVA, TIS, '15:00', core_to=ZAS, sp=158, lay=2), leg(TIS, IVA, '15:06', core_to='Říčany', sp=215, lay=2), window=['12:00', '19:30']),
 sim('153 Říčany', 480, '1 bus: Ivančice, náměstí 14:30 and 16:30 – Zastávka – Říčany, 58 minutes; back 13:30 and 15:30, 54 minutes.',
     leg(IVA, 'Říčany', ['14:30', '16:30'], notvia=[TIS], sp=206, lay=2), leg('Říčany', IVA, ['13:30', '15:30'], starts=True, sp=213, lay=2), window=['13:00', '18:00']),
 sim('153 Čebín', 480, 'Tišnov 12:46 and 13:46 to Čebín, 11 minutes; the real buses run on as 321 (card 321), in the game everyone gets off and the bus runs back to Tišnov empty. One bus.',
     one(TIS, 'Čebín', '12:46'), empty('Čebín, železniční stanice', TIS, 11, 'empty to Tišnov, no stops, 11 minutes as the trip'), one(TIS, 'Čebín', '13:46'), empty('Čebín, železniční stanice', TIS, 11, 'empty to Tišnov, no stops, 11 minutes as the trip'), window=['12:40', '14:20']))

CUR = '154'; ZID, MED, DK = 'Židlochovice, železniční stanice', 'Medlov', 'Dolní Kounice, Masarykovo náměstí'
line(CUR, [IVA, 'Moravské Bránice, železniční stanice', DK, 'Syrovice', ZID, MED],
 'Ivančice – Moravské Bránice – Dolní Kounice – Pravlov – Němčičky – Syrovice – Židlochovice, hourly: Ivančice :27 (12:27 to 16:27), back past Dolní Kounice at :16 (14:16, 15:16, 16:16; Židlochovice 13:22 and 14:22). The 16:16 from Dolní Kounice is a 512 bus from Modřice (15:45), which runs on as 154 (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec); it is a slot of this hourly line, so the two stay apart: the 512 trip is a line of its own, 512 15:45 (card 512). Approximate (named): the 13:16 past Dolní Kounice stands for the 13:10 that starts there (6 minutes). Off the pattern: Židlochovice 15:22 to Dolní Kounice; the 17:16 and 18:16 past Dolní Kounice (Židlochovice 16:22 and 17:22 in the game) run only to Moravské Bránice (the 17:16 from Dolní Kounice and the 17:22 from Židlochovice), so in the game those two slots have no real trip to Ivančice. Židlochovice – Hrušovany – Medlov by its own bus (Židlochovice 12:17, 13:42, 14:42, 15:42; Medlov 12:42, 14:01, 15:01, 16:01). Dolní Kounice – Moravské Bránice shuttles in the evening (17:35, 18:35), Ivančice – Dolní Kounice 13:57, Ivančice – Silůvky – Ořechov (13:59, 15:17) and Židlochovice – Syrovice short trips are off the pattern.',
 sim('154', 60, 'Ivančice – Židlochovice, 74 minutes, at :27; back timed at Dolní Kounice :16 (Židlochovice :22). Typed for 13:00-16:20 (back: Dolní Kounice 14:16 to 16:16). Four buses.', leg(IVA, ZID, '15:27'), leg(ZID, IVA, knot=DK, knot_at=['15:16']), window=['13:00', '16:20']),
 sim('154 Medlov', 60, 'Židlochovice – Hrušovany u Brna – Medlov, 19 minutes, at :42; back at :01 past Židlochovice, škola, 20 minutes; the bus turns at Medlov in the same minute, as in the timetable. It runs 13:42 to 16:01 (the 12:17 / 12:42 round before it is off the pattern; the repeats after 16:01 have no real trip). One bus.',
     leg(ZID, MED, '14:42'), leg(MED, ZID, '15:01', lay=0), window=['13:30', '16:30']))

CUR = '512'; MZ, KUP = 'Modřice, železniční stanice', 'Kupařovice'
line(CUR, [MZ, 'Syrovice', DK, 'Trboušany', KUP],
 'Modřice – Rajhrad – Syrovice – Bratčice – Mělčany – Dolní Kounice – Trboušany – Kupařovice. Hourly to Kupařovice: Modřice :30 (12:30 to 18:30; the 13:30 runs on to Malešovice), back past Dolní Kounice :01 (12:01 to 19:01; from Kupařovice :45, but the 16:01 starts at Dolní Kounice, the Kupařovice bus then leaving at 15:16, and the 19:01 starts at Trboušany 18:53). Between Modřice and Dolní Kounice a second bus an hour: Modřice :00 (15:00, 16:00, 17:00, 18:00; the 16:00 runs on to Kupařovice) and Dolní Kounice :31 (14:31, 15:31 from Kupařovice 15:16, 16:31, 17:31), turning in 2 minutes at each end. Approximate (named): the 17:30 from Modřice ends at Trboušany; the 15:45 and 18:45 from Kupařovice stand for the trips that start at Dolní Kounice 16:01 and Trboušany 18:53. Off the pattern: Modřice 14:45 and 19:30 to Dolní Kounice; Dolní Kounice 15:16. The 15:45 runs on at Dolní Kounice as 154 at 16:16 to Ivančice (a through bus; the 154 trip is a slot of hourly 154, so they stay apart): the 15:45 is a line of its own, 512 15:45.',
 sim('512', 60, 'Modřice – Kupařovice, 46 minutes, at :30; back timed at Dolní Kounice :01 (Kupařovice :45). Typed for 12:00-19:00; the 17:30 ends at Trboušany. Two buses.',
     leg(MZ, KUP, '15:30'), leg(KUP, MZ, knot=DK, knot_at=['16:01']), window=['12:00', '19:00']),
 sim('512 Dolní Kounice', 60, 'Modřice – Dolní Kounice, 29 minutes, at :00 (the 16:00 runs on to Kupařovice); back from Dolní Kounice at :31, 27 minutes; the bus turns in 2 minutes at each end, as the real one does. It runs 14:31 to 18:00; the repeats outside have no real trip. One bus.', leg(MZ, DK, '17:00', lay=2, rt=29), leg(DK, MZ, '16:31', lay=2), window=['14:30', '18:30']),
 sim('512 15:45', 480, 'Modřice 15:45 to Dolní Kounice, 29 minutes; the real bus runs on as 154 to Ivančice (card 154), in the game everyone gets off and the bus runs back to Modřice empty. One bus.',
     one(MZ, DK, '15:45'), empty(DK, MZ, 27, 'empty to Modřice, no stops, 27 minutes as the trips back'), window=['15:40', '16:50']), anchor='16:00')

# ------------------------------------------------------------------------------------------------ south: Modřice, Rajhrad, Židlochovice, Pohořelice
CUR = '105'; ZVO, MIK, POH = 'Brno, ÚAN Zvonařka', 'Mikulov, železniční stanice', 'Pohořelice, náměstí'; PZJ = 'Pohořelice, průmyslová zóna jih'
line(CUR, [ZVO, UH, POH, 'Pasohlávky, rozcestí Ivaň', MIK],
 'Brno, ÚAN Zvonařka – Modřice – Pohořelice – Pasohlávky – Dolní Dunajovice – Mikulov, about hourly, more often from 12:55 to 15:35 out of Brno and until 16:10 into Brno: Zvonařka :35 from 14:35 to 18:35, Mikulov :10 from 16:10 to 18:10. At the shift change buses run from Brno to the Pohořelice industrial zone (13:05, back 14:37, two buses at once). Some buses call at Pasohlávky, Aqualand Moravia. Simplified: the line every 60 with two rows and the shift line; before 22 Dec it was every 480 with 6 of the 10 to 12 trips.',
 sim('105', 60, 'Every 60, 3 buses: Zvonařka :35 – Pohořelice – Pasohlávky, Aqualand Moravia – Mikulov, železniční stanice, 80 minutes, the road of the 14:35; back :10, 80 minutes, the road of the 16:10 and 18:10.',
     leg(ZVO, MIK, '15:35', core_to='Mikulov, u parku', sp=341, lay=2), leg(MIK, ZVO, '16:10', sp=342, lay=2), window=['14:30', '19:00']),
 sim('105 Pohořelice', 480, '1 bus: Zvonařka 13:05 – Pohořelice, průmyslová zóna jih, 33 minutes, back 14:37, 33 minutes, as at the shift change; and 15:12, back 16:07, for the 15:05 from Brno and the 15:25 from Mikulov, which pass here at about these minutes.',
     leg(ZVO, PZJ, ['13:05', '15:12'], notvia=[MIK], sp=571, lay=2), leg(PZJ, ZVO, ['14:37', '16:07'], starts=True, sp=572, lay=2), window=['13:00', '17:00']), anchor='16:00')

CUR = '504'
line(CUR, [UH, 'Rajhrad, železniční stanice', 'Syrovice', 'Ledce, obecní úřad', POH],
 'Ústřední hřbitov – Modřice – Rajhrad – Syrovice – Ledce – Medlov – Pohořelice, hourly: Ústřední hřbitov :10 (13:10 to 18:10), Pohořelice :00 (15:00 to 18:00, 20:00). The bus turns at Pohořelice in the same minute, as in the timetable. Approximate (named): the 14:00 from Pohořelice stands for the 14:12, the 19:10 from Ústřední hřbitov for the 19:00 (10 minutes); the 19:00 from Pohořelice and the 12:10 from Ústřední hřbitov have no real trip. The 14:40 to Ledce (back 15:11) and the 15:40 to Pohořelice are one more bus, on a line of its own, 504 Ledce. Off the pattern: Pohořelice 12:30. A diversion timetable valid to 31 March 2027.',
 sim('504', 60, 'Ústřední hřbitov – Pohořelice, náměstí, 50 minutes, at :10; back 52 minutes at :00. Typed for 14:30-18:30. Two buses.', leg(UH, POH, '15:10'), leg(POH, UH, '16:00', lay=0), window=['14:30', '18:30']),
 sim('504 Ledce', 480, 'Ústřední hřbitov 14:40 – Ledce, obecní úřad, 31 minutes; back at once at 15:11, 28 minutes; Ústřední hřbitov 15:40 – Pohořelice, náměstí, 50 minutes; then back to Ústřední hřbitov without passengers. The turns are the real ones of this bus. One bus.',
     one(UH, 'Ledce, obecní úřad', '14:40', notvia=[POH]), one('Ledce, obecní úřad', UH, '15:11', lay=0, notvia=[POH]), one(UH, POH, '15:40', lay=1), empty(POH, UH, 52, 'empty to Ústřední hřbitov, no stops, 52 minutes as the trips back'), window=['14:30', '17:30']))

CUR = '505'; MSM = 'Modřice, smyčka'
line(CUR, [MSM, 'Rajhrad, železniční stanice', ZID],
 'Modřice, smyčka – Rajhrad – Holasice – Vojkovice – Židlochovice, every 30 minutes: Modřice :03 and :33 (14:03 to 18:33), Židlochovice :00 and :30 (14:00 to 18:00). The line starts at 13:15 / 13:18: Modřice 13:18 and Židlochovice 13:15 and 13:45 are off the pattern (the 13:33 from Modřice has no real trip), and the 18:30 from Židlochovice has none either. Short trips Židlochovice – Rajhrad at midday and in the evening (18:45) are off the pattern. The 19:14 from Rajhrad runs on at Židlochovice as 520 (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec); the 520 trip is a slot of that hourly line, so they stay apart: the 19:14 is a line of its own, 505 19:14 (in the game the bus runs back to Rajhrad empty).',
 sim('505', 30, 'Modřice, smyčka – Židlochovice, železniční stanice, 21 minutes each way, Modřice :03 and :33, Židlochovice :00 and :30. Typed for 14:00-18:30. Two buses.', leg(MSM, ZID, '15:03'), leg(ZID, MSM, '15:00'), window=['14:00', '18:30']),
 sim('505 19:14', 480, 'Rajhrad 19:14 to Židlochovice, autobusová stanice, 10 minutes; the real bus runs on as 520 (card 520), in the game everyone gets off and the bus runs back to Rajhrad empty. One bus.',
     one('Rajhrad, železniční stanice', 'Židlochovice, autobusová stanice', '19:14'), empty('Židlochovice, autobusová stanice', 'Rajhrad, železniční stanice', 10, 'empty to Rajhrad, no stops, 10 minutes as the trip'), window=['19:00', '19:40']))

CUR = '509'; CHN, CHS, MEN, CTP, RJV = 'Brno, Chrlické náměstí', 'Brno, Chrlice, smyčka', 'Měnín, obchodní středisko', 'Modřice, CTP DHL', 'Rajhradice, váha'
line(CUR, [CHN, CHS, RJV, MEN, CTP],
 'Brno, Chrlické náměstí – Chrlice – Rebešovice – Rajhradice – Otmarov – Měnín, every 30 minutes: Chrlické náměstí :21 and :51 (14:21 to 19:21), Měnín :22 and :52 (14:52 to 18:52). Before 14:21 the line is hourly (Chrlické náměstí 12:21, 13:21; Měnín 12:52, 13:52): the 12:51 and 13:51 from Chrlické náměstí (the 13:51 runs only to Rajhradice) and the 12:22, 13:22 and 14:22 from Měnín have no real trip (the 14:32 from Rajhradice is off the pattern), and the 19:22 and 19:51 have no real trip. A second line serves the Modřice industrial zone (CTP DHL, Inventec): CTP :10 and :40 through Chrlice to Rajhradice (13:40 to 15:40; from 16:10 hourly :10 to Chrlice only), back by Modřice, drůbežářské závody from Rajhradice :15 and :45 or from Chrlice, past Chrlice at :21 and :51 (12:51 to 17:21; none at 15:51). From 1 January 2027 the 17:21 from Chrlice ends at Modřice, železniční stanice, and the last bus back starts there at 18:27. Chrlické náměstí – Rajhradice short trips are off the pattern.',
 sim('509', 30, 'Chrlické náměstí – Měnín, 19 minutes, at :21 and :51; back 18 minutes at :22 and :52. Typed for 14:30-19:00. Two buses.', leg(CHN, MEN, '15:21'), leg(MEN, CHN, '15:22'), window=['14:30', '19:00']),
 sim('509 Modřice', 30, 'Modřice, CTP DHL – Modřice, železniční stanice – Chrlice – Rebešovice – Rajhradice, váha, 33 minutes, at :10 and :40; back from Rajhradice at :15 and :45 by Modřice, drůbežářské závody, 25 minutes, timed past Chrlice at :21 and :51 (the 12:51, 13:21, 13:51 and 17:21 start at Chrlice; the 12:51 and the 13:21 go by drůbežářské závody, the others straight, a minute shorter). Typed for 13:30-16:30. Approximate (named): the 15:45 from Rajhradice has no real trip; the 16:10 from CTP ends at Chrlice. Before it the 13:10 from CTP has no real trip (the first is 13:40); after it the CTP 16:40 and 17:40 and the Rajhradice 17:45 and later have no real trip, and the CTP 17:10 ends at Chrlice; at 18:10 there is none (a real bus leaves Modřice, železniční stanice at 18:27). Two buses.',
     leg(CTP, RJV, '14:10', core_to=CHS), leg(RJV, CTP, knot=CHS, knot_at=['14:21'], knot_rt=6, stops=path(372)[:path(372).index(S(CHS))] + path(380), rt=25), window=['13:30', '16:30']), anchor='15:00')

CUR = '511'; BOB = 'Modřice, Bobrava, střed'; RAJ, SYR, POP, HOP = 'Rajhrad, železniční stanice', 'Syrovice', 'Popovice', 'Rajhrad, hospic'
line(CUR, [MZ, BOB, RAJ, SYR, POP],
 'Modřice, železniční stanice – Bobrava shuttles at 13:05, 14:05, 16:05 and 18:05 (back :18), and two rounds Rajhrad – Syrovice – Popovice – Rajhrad (12:58, 14:15). The 12:47 from Modřice to Rajhrad and the 15:12 back are the line 511 Rajhrad. The 15:11 Modřice, Agropodnik – smyčka is off the pattern. The 14:37 from Popovice runs on at Rajhrad as 514 to Opatovice (IDS JMK vehicle blocks of 28 Sep 2026, the same trips in January); that 514 trip is a slot of 514, so it stays on 514. Timetable from 1 January 2027. Simplified: the two rounds are one line of two rows; before 22 Dec they were two lines of 6 rows, each with three empty runs, and the 12:47 and 15:12 had no line.',
 sim('511', 480, 'Modřice, železniční stanice – Bobrava, střed, 13 minutes, at 13:05, 14:05, 16:05 and 18:05; back 9 minutes at 13:18, 14:18, 16:18 and 18:18. 1 bus.', leg(MZ, BOB, ['13:05', '14:05', '16:05', '18:05']), leg(BOB, MZ, ['13:18', '14:18', '16:18', '18:18'], lay=0), window=['13:00', '18:30']),
 sim('511 Popovice', 480, '1 bus: Rajhrad, železniční stanice 12:56 and 14:11 – hospic – Syrovice – Popovice, 24 minutes, 2 minutes before the real bus, which turns at Popovice at once; back 13:22 and 14:37 to Rajhrad, železniční stanice, 6 minutes. At Syrovice the bus runs straight on. Popovice has no other line.',
     leg(RAJ, POP, knot=HOP, knot_at=['12:58', '14:13'], knot_rt=2, core_to=SYR, stops=path(101) + path(102)[1:], rt=24, lay=2), leg(POP, RAJ, ['13:22', '14:37'], core_to='Rajhrad, městský úřad', sp=107, lay=2), window=['12:30', '15:00']),
 sim('511 Rajhrad', 480, '1 bus: Modřice, železniční stanice 12:47 – Rajhrad, železniční stanice, 11 minutes; back 15:12, 10 minutes.',
     leg(MZ, RAJ, '12:47', sp=109, lay=2), leg(RAJ, MZ, '15:12', lay=2), window=['12:30', '15:30']))

CUR = '513'; JM = 'Jezeřany-Maršovice, točna'
line(CUR, [MZ, 'Syrovice', 'Medlov', JM],
 'Modřice – Rajhrad – Syrovice – Bratčice – Němčičky – Pravlov – Medlov – Jezeřany-Maršovice, hourly: Modřice :11 (13:11 to 17:11; the 17:11 straight, without Medlov), Jezeřany-Maršovice :28 (12:28 to 17:28). Out by Medlov. Approximate (named): the 15:11 from Modřice stands for the 15:26 (15 minutes late), the 12:11 for the 12:00; the 18:11 from Modřice and the 18:28 from Jezeřany-Maršovice have no real trip. Off the pattern: Modřice 18:56 (its bus comes from Jezeřany-Maršovice 17:28 and goes back at 19:55; the 19:11 slot stands for it, 15 minutes off) and 20:30.',
 sim('513', 60, 'Modřice – Jezeřany-Maršovice, točna, 44 minutes by Medlov, at :11; back 33 minutes at :28. Typed for 13:00-18:00; the 15:11 stands for the real 15:26. Two buses.', leg(MZ, JM, '16:11', stops_via=['Medlov']), leg(JM, MZ, '16:28'), window=['13:00', '18:00']), anchor='16:30')

CUR = '514'; OPA = 'Opatovice'
line(CUR, ['Rajhrad, železniční stanice', RJV, OPA],
 'Rajhrad – Rajhradice – Opatovice, every 30 minutes: Rajhrad :13 and :43 (14:13 to 17:43, 18:43), Opatovice :26 and :56 (14:26 to 17:56). The 14:43 is the 511 bus from Popovice (on the card of 511). Before 14:13 the line is hourly at other minutes (Rajhrad 12:30, 13:28; Opatovice 12:12, 13:12, 13:44): off the pattern (the 13:13 and 13:43 from Rajhrad stand for the 13:28 at 15 minutes, the 13:56 from Opatovice for the 13:44 at 12). In the evening the 18:13 from Rajhrad and the 18:26 and 18:56 from Opatovice have no real trip (Opatovice 19:11). Rajhrad, hospic – Rajhradice short trips are off the pattern.',
 sim('514', 30, 'Rajhrad, železniční stanice – Opatovice, 12 minutes, at :13 and :43; back 15 minutes at :26 and :56; the bus turns in 1 and 2 minutes, as in the timetable. Typed for 14:00-18:00. One bus.', leg('Rajhrad, železniční stanice', OPA, '15:13', lay=2), leg(OPA, 'Rajhrad, železniční stanice', '15:26', lay=1), window=['14:00', '18:00']))

CUR = '520'; ZAS_ = 'Židlochovice, autobusová stanice'; PRI = 'Přísnotice'
line(CUR, [ZAS_, 'Žabčice, železniční stanice', PRI],
 'Židlochovice – Žabčice – Přísnotice, hourly: Židlochovice, autobusová stanice :26 (12:26 to 19:26), Přísnotice :45 (14:45 to 18:45). The 13:26 runs on to Vranovice and comes back from there at 13:51: that is the line 520 Vranovice, so at 13:26 two buses leave Židlochovice in the game. The 13:45 and the 19:45 from Přísnotice have no real trip. The 19:26 is the 505 bus from Rajhrad 19:14 (through, IDS JMK block): a slot of this line, so the two stay apart; the 505 trip is a line of its own, 505 19:14 (card 505). The 14:00 / 14:15 and 12:45 short trips are off the pattern, on the stops of this line.',
 sim('520', 60, 'Židlochovice, autobusová stanice – Přísnotice, 17 minutes, at :26; back 15 minutes at :45. Typed for 13:00-19:30. One bus.', leg(ZAS_, PRI, '15:26'), leg(PRI, ZAS_, '15:45'), window=['13:00', '19:30']),
 sim('520 Vranovice', 480, 'Židlochovice, autobusová stanice 13:26 – Přísnotice – Vranovice, železniční stanice, 25 minutes; back at once at 13:51, 22 minutes, the same bus as in reality. The only buses between Přísnotice and Vranovice. One bus.',
     one(ZAS_, 'Vranovice, železniční stanice', '13:26'), one('Vranovice, železniční stanice', ZAS_, '13:51', lay=0), window=['13:15', '14:30']))

CUR = '528'; BLU = 'Blučina, náměstí'
line(CUR, [ZID, BLU],
 'Židlochovice – Blučina, every 30 minutes in the late afternoon: Židlochovice :28 and :58 (15:58 to 17:28), Blučina :17 and :47 (16:17 to 17:17); before and after it about hourly (Židlochovice 12:08 to 14:28 and 18:23, 19:23). The 13:08 runs on to Měnín (back 13:29), whose stops 151 and 509 serve. Simplified: every 30 with two rows; before 22 Dec it was every 480 with 8 of the 10 trips.',
 sim('528', 30, 'Every 30, 1 bus: Židlochovice, železniční stanice :28 and :58 – Blučina, náměstí, 11 minutes; back :17 and :47, 9 minutes.',
     leg(ZID, BLU, '16:28', lay=2), leg(BLU, ZID, '16:47', lay=2), window=['14:15', '17:30']), anchor='16:30')

CUR = '530'; VRA, DRN = 'Vranovice, železniční stanice', 'Drnholec'
line(CUR, [VRA, 'Ivaň', 'Pasohlávky, rozcestí Ivaň', DRN],
 'Vranovice – Ivaň – Pasohlávky – Brod nad Dyjí – Drnholec, hourly: Vranovice :15 (14:15 to 17:15, 19:15), Drnholec :15 (13:15, 15:15 to 17:15). The 13:45 from Vranovice is the 165 bus from Hustopeče and the 14:25 from Drnholec its way back (on the card of 165). Approximate (named): the 18:15 from Vranovice runs only to Ivaň; the 18:15 from Drnholec stands for the 18:10; the 14:15 and 19:15 from Drnholec have no real trip. The 19:15 from Vranovice runs on at Drnholec as 174 to Nový Přerov (19:45): a through bus, kept apart because the 530 trip is a slot of this hourly line; the 174 part is a line of its own, 174 19:45, on the Břeclavsko · Hodonínsko sheet.',
 sim('530', 60, 'Vranovice, železniční stanice – Drnholec, 30 minutes each way, at :15 from both ends. Typed for 15:00-18:00. Two buses.', leg(VRA, DRN, '15:15'), leg(DRN, VRA, '16:15'), window=['15:00', '18:00']))

CUR = '165'; HUS = 'Hustopeče, autobusové nádraží'
line(CUR, [POH, 'Přibice, kostel', VRA, 'Starovice', HUS],
 'Pohořelice – Přibice – Vranovice – Velké Němčice – Uherčice – Starovice – Hustopeče, hourly: Pohořelice :24, Hustopeče :47 (13:24 to 18:24 and 13:47 to 18:47). The 13:24 and 14:24 and the 12:45 from Vranovice go through the centre of Velké Němčice (škola, obecní úřad), the later ones by the main road; in the game every bus to Hustopeče goes through the centre. Back the line keeps the main road, as the real one does; the 14:27 from Hustopeče, the only afternoon bus from there into the centre, is a line of its own, 165 Velké Němčice. Short trips Vranovice – Pohořelice and Hustopeče – Vranovice are off the pattern. The 13:17 from Hustopeče runs on at Vranovice as 530 to Drnholec (13:45; IDS JMK vehicle blocks): both trips are off their lines\' patterns, so they are typed together as "165 + 530".',
 sim('165', 60, 'Pohořelice – Hustopeče, 53 minutes through the centre of Velké Němčice, as the 13:24 and 14:24 run (the 15:24 to 18:24 keep the main road, 48 minutes); back 47 minutes by the main road. It runs 13:24 to 18:47; the repeats outside have no real trip to or from Pohořelice. Three buses.', leg(POH, HUS, '15:24', sp=28, lay=2), leg(HUS, POH, '15:47'), window=['13:00', '19:00']),
 sim('165 Velké Němčice', 480, 'Hustopeče 14:27 to Velké Němčice, obecní úřad, 21 minutes, where the real trip ends; then back to Hustopeče without passengers (21 minutes, as the way out). One bus.',
     one(HUS, 'Velké Němčice, obecní úřad', '14:27'), empty('Velké Němčice, obecní úřad', HUS, 21, 'empty to Hustopeče, no stops, 21 minutes as the way out'), window=['14:00', '15:30']),
 sim('165 + 530', 480, 'Hustopeče 13:17 – Vranovice as 165, on as 530 at 13:45 to Drnholec, back from Drnholec 14:25 as 530 (also off its pattern), then empty to Hustopeče (27 minutes, as the 13:17 takes). One bus.',
     leg(HUS, VRA, '13:17', notvia=[POH]), leg8('530', VRA, DRN, '13:45'), leg8('530', DRN, VRA, '14:25'), empty(VRA, HUS, 27, 'empty to Hustopeče, no stops'), window=['13:00', '15:00']))

CUR = '151'; JIR, KOB, SOK, ZAT, UJE = 'Brno, Jírova', 'Kobylnice, obecní úřad', 'Sokolnice, železniční stanice', 'Žatčany, náves', 'Újezd u Brna, škola'
line(CUR, [JIR, 'Šlapanice, Riegrova', KOB, SOK, ZAT, MEN, ZID],
 'Brno, Jírova – Podolí – Šlapanice – Kobylnice – Sokolnice – Žatčany – Měnín – Blučina – Židlochovice. Jírova :15 every hour, each to its own end: Židlochovice (12:15, 14:15), Sokolnice (13:15, 18:15), Měnín (15:15, 17:15), Kobylnice (16:15); back from Židlochovice 13:56, 14:56 and 16:56, from Kobylnice also 13:42, 16:42 and 18:42, and between Židlochovice and Měnín 15:31 and back 16:12. The 13:15 to Sokolnice runs on as 610 to Dambořice (13:56; IDS JMK block) and that bus comes back as 610 at 14:56: line 151 + 610 (the 151 part has more stops, so it is on this sheet). Jírova :45 to Kobylnice and back from Kobylnice :12 is the line 151 Kobylnice, every hour. The 12:45 to Kobylnice (a slot of 151 Kobylnice) runs on as line 48 Kobylnice 13:12 – Prace and back Prace 13:38 – Kobylnice, then as 151 from Kobylnice 13:42 to Jírova (IDS JMK vehicle blocks): the bus is a 151 bus, the two 48 trips are line 48 of the Brno buses sheet; the 13:12 has a slot there, the 13:38 has none (the real 13:34 leaves 4 min before it). The Sokolnice – Žatčany trips that run on as 612 are the line "151 + 612". The short trips Jírova 16:45, 18:45 and 19:15 to Šlapanice and Šlapanice 17:21 and 19:51 to Jírova are off the pattern, on the stops of this line. Simplified: every :15 bus runs to Židlochovice, one line every 60 with two rows; before 22 Dec this was three lines, one per bus, with 3 to 6 rows.',
 sim('151', 60, 'Every 60, 3 buses: Brno, Jírova :15 – Kobylnice – Sokolnice – Měnín – Židlochovice, železniční stanice, 75 minutes; back :56 (Kobylnice :42), 75 minutes.',
     leg(JIR, ZID, '14:15', core_to=SOK, sp=59, skip=['13:15'], lay=2), leg(ZID, JIR, '14:56', core_to=MEN, sp=62, lay=2), window=['12:00', '19:00']),
 sim('151 + 610', 480, 'One bus, as the 28 Sep working runs it: Jírova 13:15 to Sokolnice (13:50) as 151, on at 13:56 as 610 to Dambořice (passengers stay on; IDS JMK vehicle block), back at 14:56 as 610 to Sokolnice; then back to Jírova without passengers (35 minutes, as the 13:15 takes; assumed). 610 Dambořice on the Vyškovsko sheet runs every 30 (Sokolnice :26 and :56, Dambořice :19 and :49), so Sokolnice has a 610 at 13:56 there too. One bus.',
     one(JIR, SOK, '13:15'), one(SOK, 'Dambořice', '13:56', L='610'), one('Dambořice', SOK, '14:56', L='610'), empty(SOK, JIR, 35, 'empty to Brno, Jírova, no stops, 35 minutes as the 13:15 takes (assumed)'), window=['13:00', '16:00']),
 sim('151 Kobylnice', 60, 'Jírova – Podolí – Šlapanice – Kobylnice, 27 minutes, at :45; back 29 minutes at :12. The bus turns at Kobylnice in the same minute, as in the timetable. Typed for 13:30-16:30; outside it the 13:12 from Kobylnice (the 12:45 bus runs on to Prace as 48) and the 17:12 and 18:12 have no real trip, and the 16:45 ends at Šlapanice. One bus.',
     leg(JIR, KOB, '14:45', notvia=[SOK]), leg(KOB, JIR, '15:12', lay=0, starts=True), window=['13:30', '16:30']),
 sim('151 + 612', 480, 'Sokolnice – Újezd u Brna – Žatčany as 151 (13:04, 15:34; the 13:54 waits at Újezd u Brna, škola and leaves at 14:08), on at Žatčany as 612 back to Sokolnice (13:11, 14:11, 15:41): the same bus, passengers stay on (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec). One bus.',
     leg(SOK, ZAT, knot=UJE, knot_at=['13:08', '14:08', '15:38'], sp=75), leg8('612', ZAT, SOK, ['13:11', '14:11', '15:41'], starts=True), window=['13:00', '16:00']))

CUR = '612'; BOL = 'Boleradice'
line(CUR, [SOK, ZAT, 'Šitbořice, Nikolčická', 'Diváky, obecní úřad', BOL],
 'Sokolnice – Telnice – Žatčany – Moutnice – Těšany – Šitbořice – Diváky – Boleradice, hourly through Žatčany: Sokolnice :26 (12:26, 14:26 to 19:26), Boleradice :17 (12:17, 15:17 to 19:17). More buses run the direct road without Žatčany and Moutnice, about hourly (Sokolnice 14:00, 15:00, 15:56, 16:56, 17:56; Boleradice 13:17, 14:45, 15:50 by Moutnice, Rozařín and Měnín, Jalovisko, 16:57 straight): a second line, typed at the real minutes (no minute repeats). Off the pattern: Sokolnice 13:26 to Šitbořice only, Boleradice 14:17 by Borkovany. In the game the 13:26 from Sokolnice and the 13:17 and 14:17 from Boleradice of the hourly line have no real trip through Žatčany (the real 13:17 runs by Jalovisko, on 612 Jalovisko). The Žatčany – Sokolnice trips at 13:11, 14:11 and 15:41 are the way back of 151 + 612. The 13:17 back runs by Jalovisko and the 14:17 by Borkovany (Borkovany is on 109, Břeclavsko · Hodonínsko sheet).',
 sim('612', 60, 'Sokolnice – Žatčany – Boleradice, 42 minutes, at :26; back 44 minutes at :17. Typed for 14:30-19:30. Two buses.', leg(SOK, BOL, '15:26', via=[ZAT]), leg(BOL, SOK, '16:17', via=[ZAT]), window=['14:30', '19:30']),
 sim('612 Jalovisko', 480, 'Sokolnice – Boleradice by the direct road, 32 minutes, at 14:00, 15:00, 15:56, 16:56 and 17:56; back by Moutnice, Rozařín and Měnín, Jalovisko at 13:17, 13:54, 14:45, 15:50 and 16:57 (41 to 47 minutes). The real 16:57 runs straight (34 minutes); the 13:54 stands for the real 5:54, eight hours earlier. Jalovisko and Rozařín have no other line. Two buses.',
     leg(SOK, BOL, ['14:00', '15:00', '15:56', '16:56', '17:56'], notvia=[ZAT]), leg(BOL, SOK, ['13:17', '13:54', '14:45', '15:50', '16:57'], notvia=[ZAT, 'Borkovany'], stops_via=['Měnín, Jalovisko']), window=['13:00', '18:30']))

# ------------------------------------------------------------------------------------------------ north: Brno, Zoologická zahrada, Královo Pole, Kuřim, Tišnov
CUR = '302'; KZ = 'Kuřim, železniční stanice'; ULU = 'Brno, U Luhu'
line(CUR, [ZOO, ULU, 'Rozdrojovice, Obecnice', 'Jinačovice', KZ],
 'Zoologická zahrada – Bystrc – Rozdrojovice – Jinačovice – Kuřim, run by ČSAD Tišnov and DPMB together; every trip of both is here. Every 30 minutes to Kuřim: Zoologická zahrada :13 and :43 (14:13 to 16:43; 13:13 and 17:13 to Kuřim, Prefa), Kuřim :23 and :53 (14:23 to 17:23; 13:23, 18:23, 18:53). Zoologická zahrada – U Luhu every 30 minutes (:28 and :58 out, :19 and :49 back, 14:28 to 17:49), mostly DPMB buses. Outside 14:00-17:30 the every-30 line keeps its minutes only in part: approximate (named) the Zoologická zahrada 18:13, 18:43, 19:13 and 19:43 stand for the 18:17, 18:47, 19:17 and 19:47 (4 minutes); the 12:13, 12:43, 13:43 and 17:43 from Zoologická zahrada (the 13:43 and 17:43 run only to Jinačovice) and the 12:23, 12:53, 13:53, 17:53 and 19:23 from Kuřim have no real trip. Off the pattern: Zoologická zahrada – Jinačovice (13:43, 17:43; back 13:00, 14:00, 18:05), Kuřim, Prefa 18:07.',
 sim('302', 30, 'Zoologická zahrada – Kuřim, železniční stanice, 23 minutes each way, Zoologická zahrada :13 and :43, Kuřim :23 and :53. Typed for 14:00-17:30. Three buses (the bus waits 17 minutes at Kuřim and 27 at Zoologická zahrada, as in the timetable).',
     leg(ZOO, KZ, '15:13'), leg(KZ, ZOO, '15:23'), window=['14:00', '17:30']),
 sim('302 U Luhu', 30, 'Zoologická zahrada – U Luhu, 7 minutes each way, ČSAD Tišnov and DPMB trips together, at :28 and :58; back :19 and :49. It runs 14:28 to 17:49; the repeats outside have no real trip. One bus.', leg(ZOO, ULU, '15:28', notvia=['Jinačovice']), leg(ULU, ZOO, '15:19', starts=True), window=['14:20', '17:50']), anchor='15:30')

CUR = '303'; VVB = 'Veverská Bítýška, náměstí'
line(CUR, [ZOO, 'Veverská Bítýška, rozcestí Mečkov', 'Hvozdec', VVB],
 'Zoologická zahrada – Hrad Veveří – Veverská Bítýška, run by ČSAD Tišnov and DPMB together; every trip of both is here. Every 30 minutes out of Brno: :43 by Mečkov (12:43 to 18:43) and :13 by Hvozdec and the Veverská Bítýška estate (12:13, 14:13 to 19:13; the 13:13 goes by Mečkov). Back by Mečkov at :21 (13:21 to 16:21, 18:21, 19:21) and :51 (13:51 to 15:51), by Hvozdec 12:15, 12:45 and 17:15. Two lines: 303 every hour both ways by Mečkov, 303 Hvozdec every hour out by Hvozdec and back by turns, by Mečkov at :51 in odd hours and by Hvozdec at :45 in even hours. Approximate (named): the 14:45 back by Hvozdec stands for the 14:51 by Mečkov (6 minutes). No real bus: out the 13:13 by Hvozdec (the real one goes by Mečkov) and the 19:43 by Mečkov, back the 12:21, 17:21, 17:51 and 19:51 by Mečkov and the 16:45 and 18:45 by Hvozdec.',
 sim('303', 60, 'Zoologická zahrada – Veverská Bítýška, náměstí by Mečkov, 21 minutes, at :43; back 19 minutes at :21. Typed for 13:00-19:00; the 17:21 back has no real bus. One bus.', leg(ZOO, VVB, '15:43', via=['Veverská Bítýška, rozcestí Mečkov']), leg(VVB, ZOO, '15:21', via=['Veverská Bítýška, rozcestí Mečkov']), window=['13:00', '19:00']),
 sim('303 Hvozdec', 120, 'Every 120 on four rows. Out every hour by Hvozdec and the Veverská Bítýška estate: Zoologická zahrada :13, 25 minutes. Back by turns: by Mečkov at :51 in odd hours (13:51, 15:51), 19 minutes, and by Hvozdec at :45 in even hours (12:45, 14:45), 25 minutes. The real 12:15 and 17:15 by Hvozdec are 30 minutes from a bus. One bus.',
     leg(ZOO, VVB, '13:13', via=['Hvozdec'], lay=2), leg(VVB, ZOO, '13:51', via=['Veverská Bítýška, rozcestí Mečkov'], lay=2),
     leg(ZOO, VVB, '14:13', via=['Hvozdec'], lay=2), leg(VVB, ZOO, '12:45', via=['Hvozdec'], sp=52, lay=2), window=['12:00', '17:45']), anchor='15:30')

CUR = '304'; NC, POD, DIL, ZAH, KTE = 'Brno, NC Královo Pole', 'Kuřim, Podlesí', 'Kuřim, Díly pod sv. Jánem', 'Kuřim, Záhoří', 'Kuřim, TE'; NAD = 'Brno, Královo Pole, nádraží'
line(CUR, [NC, 'Česká, Hlavní', KZ, 'Kuřim, TOS', POD],
 'Královo Pole – Řečkovice – Česká – Kuřim – Podlesí, every 30 minutes: NC Královo Pole :08 and :38 (13:38 to 18:08), Podlesí about :05 and :36 (14:03 to 18:03); before and after it about hourly (NC 12:23, 13:03, 18:58 and 19:58, Podlesí 12:55, 13:25, 18:55 and 19:55), where the game keeps running every 30. Inside Kuřim the real buses take a different road almost every trip: straight, round by Kuřim, Prefa, or round by Kuřim, TE. In Kuřim a town shuttle Díly pod sv. Jánem – železniční stanice – Záhoří runs every 30 minutes (Díly :15 and :45, Záhoří :29 and :59). Off the pattern: the trips from Královo Pole, nádraží to Záhoří (14:59, 18:34) and Záhoří 13:59 to NC Královo Pole. Simplified: one line every 30 with two rows, both ways by Kuřim, Prefa and TE; before 22 Dec this was four lines, one per bus, with 5 to 7 rows.',
 sim('304', 30, 'Every 30, 4 buses: NC Královo Pole :08 and :38 – Kuřim, TE – Kuřim, Prefa – Podlesí, 44 minutes; back :06 and :36 by Prefa and TE, 43 minutes. The real 18:08 ends at Kuřim, TOS, the 14:03 and 17:36 at Královo Pole, nádraží.',
     leg(NC, POD, '15:08', core_to='Kuřim, TOS', stops=path(55)[:path(55).index(KTE) + 1] + ['Kuřim, Prefa'] + path(55)[path(55).index(KTE) + 1:], rt=44, lay=2), leg(POD, NC, '15:06', core_to=NAD, sp=50, lay=2), window=['13:38', '18:10']),
 sim('304 Kuřim', 30, 'Kuřim, Díly pod sv. Jánem – železniční stanice – Záhoří, 13 minutes, at :15 and :45; back 11 minutes through the poliklinika at :29 and :59. It runs 13:59 to 18:15; in the game the 18:29 from Záhoří (the real one ends at the railway station) and the 18:45 from Díly have no real trip; Kuřim, železniční stanice 13:53 to Záhoří is off the pattern. One bus.', leg(DIL, ZAH, '15:15', lay=1), leg(ZAH, DIL, '15:29', lay=1), window=['14:00', '18:00']), anchor='15:30')

CUR = '311'; DRA = 'Drásov, náměstí'; KPR = 'Kuřim, Prefa'
line(CUR, [KZ, DRA, TIS, KPR],
 'Hourly Kuřim – Čebín – Malhostovice – Drásov – Tišnov: Kuřim, železniční stanice :23 (11:23 to 20:23), Tišnov :09 (11:09 to 17:09, 19:10). At the shift changes the bus runs on to the works: to Kuřim, Prefa (13:09 and 14:09 from Tišnov, back 14:13) and to Kuřim, TE (17:09, back 18:13). Approximate (named): the 18:09 from Tišnov has no real trip. The 14:39 from Tišnov is extra (off the pattern). The 18:55 from Drásov is the 320 bus from Malhostovice (line 320 + 311, on the card of 320). Since 22 Dec every bus runs on from the railway station to Kuřim, Prefa, as the shift buses do, in the time it would otherwise wait at the station. The list of real departures below is read at the railway station (:23).',
 sim('311', 60, 'Every 60, 2 buses: Tišnov :09 – Kuřim, železniční stanice (:33) – Kuřim, Prefa, 31 minutes; back :13 (železniční stanice :23), 32 minutes. The 18:09 from Tišnov has no real trip.',
     leg(TIS, KPR, '15:09', core_to=KZ, sp=109, lay=2), leg(KPR, TIS, knot=KZ, knot_at=['15:23'], knot_rt=10, sp=18, lay=2), window=['12:00', '20:00']))

CUR = '312'; LAZ = 'Lažánky'; KTE_, BRN, SVT = 'Kuřim, TE', 'Braníškov', 'Svatoslav, obecní úřad'
line(CUR, [KZ, 'Moravské Knínice', VVB, LAZ, BRN, 'Deblín, obecní úřad', TIS, KTE_],
 'Kuřim – Moravské Knínice – Chudčice – Veverská Bítýška – Lažánky – Maršov – Braníškov – Deblín – Úsuší – Nelepeč – Vohančice – Tišnov, hourly: Kuřim, železniční stanice :23 (12:23, 14:23 to 19:23), Tišnov :36 (12:36 to 17:36, 18:37). Five buses each way in the afternoon also call at the works, Kuřim, TOS or TE (14:14 and 18:14 from TE). About half of the buses go through Úsuší village, the others past it. Between Kuřim and Lažánky a second bus an hour, some on to Braníškov: Kuřim :53 (13:53 to 17:53), back from Lažánky :36 (14:36 from Braníškov, 15:36, 16:36, 17:36). Two trips run between Tišnov and Svatoslav by Deblín (Svatoslav 14:00, Tišnov 19:37). In the game the 19:36 from Tišnov, the 13:37 and 18:37 from Lažánky and the 18:53 from Kuřim have no real trip; the 13:14 from TE runs on to Tišnov, the real one ends at Braníškov. Off the pattern: Tišnov 15:06 and Kuřim 15:08 to Veverská Bítýška, on the stops of this line. Since 22 Dec every bus from Tišnov runs on from the railway station to Kuřim, TE, all buses go through Úsuší, and the buses to Lažánky run on to Braníškov. The lists of real departures below are read at the railway station (:23) and at Lažánky (:37).',
 sim('312', 60, 'Every 60, 3 buses: Tišnov :36 by Úsuší – Deblín – Veverská Bítýška – Kuřim, železniční stanice (:33) – Kuřim, TE, 64 minutes; back :14 (železniční stanice :23) the same way, 66 minutes.',
     leg(TIS, KTE_, '15:36', core_to=KZ, sp=111, lay=2), leg(KTE_, TIS, knot=KZ, knot_at=['15:23'], knot_rt=9, stops=path(38)[:path(38).index(KZ)] + path(110)[path(110).index(KZ):], rt=66, lay=2), window=['14:00', '19:00']),
 sim('312 Lažánky', 60, 'Every 60, 2 buses: Kuřim, železniční stanice :53 – Veverská Bítýška – Lažánky – Braníškov, 34 minutes; back :29 (Lažánky :37), 35 minutes. Typed for 14:00-18:00.',
     leg(KZ, BRN, '16:53', core_to=LAZ, notvia=[TIS], sp=42, lay=2), leg(BRN, KZ, knot=LAZ, knot_at=['16:37'], knot_rt=8, notvia=[TIS], sp=37, lay=2), window=['14:00', '18:00']),
 sim('312 Svatoslav', 480, '1 bus: Svatoslav, obecní úřad 14:00 – Deblín – Tišnov, železniční stanice, 20 minutes; back from Tišnov 19:37, 19 minutes.',
     leg(SVT, TIS, '14:00', starts=True, sp=160, lay=2), leg(TIS, SVT, '19:37', notvia=[KZ], sp=53, lay=2), window=['13:45', '20:00']))

CUR = '320'; NUZ, LIP, CEB, SEN = 'Malhostovice, Nuzířov', 'Lipůvka', 'Čebín, železniční stanice', 'Sentice, obecní úřad'
line(CUR, [SEN, CEB, DRA, NUZ, LIP],
 'Sentice – Čebín – Drásov – Malhostovice – Lipůvka, hourly: from Sentice :24 past Čebín :30 (12:30 to 18:30), in turn to Malhostovice, Nuzířov and one stop on to Lipůvka; back past Malhostovice, Nuzířov :12 (13:12 to 18:12) to Čebín :28. The same buses run 321: on the card of 321, line 321 + 320. The 18:47 from Nuzířov runs on at Drásov as 311 to Tišnov (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec): both trips are off their lines\' patterns, so they are typed together as "320 + 311".',
 sim('320 + 311', 480, 'Malhostovice, Nuzířov 18:47 – Drásov as 320, on at 18:55 as 311 to Tišnov; then empty back to Nuzířov (about 20 minutes, estimated). One bus.',
     leg(NUZ, DRA, '18:47', starts=True), leg8('311', DRA, TIS, '18:55', starts=True), empty(TIS, NUZ, 20, 'empty to Malhostovice, Nuzířov, no stops, about 20 minutes (estimated)'), window=['18:30', '20:30']))

CUR = '321'; SKA = 'Skalička, chaloupky'
line(CUR, [CEB, 'Drásov, kostel', SKA, SEN],
 'Čebín – Drásov – Všechovice – Skalička, hourly: Čebín :00 (13:00 to 18:00), Skalička :37 (13:37 to 18:37) back past Čebín to Sentice :04 (the 18:37 ends at Čebín). At Sentice the bus leaves at :24 as 320, past Čebín :30 to Malhostovice, Nuzířov or Lipůvka, and comes back to Čebín at :28 for the next 321; everyone changes at both ends. The 12:30, 13:30 and 18:30 as 320 start at Čebín. One line of both takes 3 buses, 321 and 320 apart 4. The 13:00 and 14:00 from Čebín are 153 buses from Tišnov (12:46, 13:46; IDS JMK vehicle blocks); they are slots of this hourly line, so the 153 trips Tišnov – Čebín are a line of their own, 153 Čebín (card 153). Simplified: every 320 runs to Lipůvka (every second real one ends one stop before, at Nuzířov), so the round is the same every hour and has 4 rows; before 22 Dec it was every 120 with 8 rows.',
 sim('321 + 320', 60, 'Čebín, železniční stanice – Skalička, chaloupky as 321 at :00, 21 minutes; back at :37 past Čebín to Sentice, obecní úřad, 27 minutes; on as 320 at :24 past Čebín :30 to Lipůvka, 27 minutes; back at :06 (Nuzířov :12) to Čebín, 22 minutes. Typed for 13:00-18:40. 3 buses.',
     leg(CEB, SKA, '16:00', lay=2), leg(SKA, SEN, '16:37', core_to=CEB, sp=20, lay=2), leg8('320', SEN, LIP, knot=CEB, knot_at=['15:30'], knot_rt=6, core_to=NUZ, sp=61, lay=2), leg8('320', LIP, CEB, knot=NUZ, knot_at=['16:12'], knot_rt=6, sp=12, lay=2), window=['13:00', '18:40']), anchor='16:00')

CUR = '331'; PEJ = 'Tišnov, Pejškov'
line(CUR, [TIS, 'Březina', 'Heroltice', PEJ],
 'Tišnov – Hradčany – Březina – Heroltice – Pejškov, hourly out of Tišnov at :57 from 13:57 to 17:57 (and 12:47 and 19:57); back from Pejškov 13:10, 15:40, 17:20 and 18:20, some by Vohančice, Závist. The 13:57 goes on to Deblín and comes back at 14:41; Deblín has 312 from Tišnov every hour and 411. Simplified: one line every 60 with two rows; before 22 Dec this was one bus with 8 rows.',
 sim('331', 60, 'Every 60, 1 bus: Tišnov, železniční stanice :57 – Heroltice – Tišnov, Pejškov, 21 minutes; back :20 the same road, 21 minutes.',
     leg(TIS, PEJ, '15:57', sp=11, lay=2), leg(PEJ, TIS, '17:20', sp=12, lay=2), window=['12:50', '18:30']), anchor='17:00')

CUR = '332'; HD, RAS, LOM, LOS, BUK = 'Hluboké Dvory', 'Rašov, hostinec', 'Lomnice, náměstí', 'Lomnice, škola', 'Bukovice, rozcestí 1.0'
line(CUR, [TIS, 'Železné, obec', HD, BUK, RAS, LOM],
 'Tišnov – Železné – Hájek – Jamné – Rohozec – Unín – Hluboké Dvory – Bukovice – Rašov – Lomnice: Tišnov at :36 (12:36 to 16:36) and 18:06, to a different end each time: Lomnice (12:36), Rašov (14:36, 18:06), Bukovice (15:36) and Hluboké Dvory (13:36, 16:36). Simplified: every bus runs to Rašov, every 90, and the school trip Tišnov – Lomnice stays as it is; before 22 Dec this was two lines, one per bus, with 8 and 5 rows.',
 sim('332', 90, 'Every 90, 1 bus: Tišnov 13:36, 15:06 and so on – Hluboké Dvory – Bukovice – Rašov, hostinec, 38 minutes; back 14:22, 15:52 and so on the same road, by Bukovice, Unín and Hluboké Dvory, 38 minutes.',
     leg(TIS, RAS, '13:36', core_to=HD, notvia=[LOM], sp=23, lay=2), leg(RAS, TIS, '15:52', notvia=[LOM], stops=path(28)[:2] + path(30) + path(32)[1:], rt=38, lay=2), window=['12:00', '20:00']),
 sim('332 Lomnice', 480, '1 bus: Tišnov 12:36 – Hluboké Dvory – Rašov – Lomnice, náměstí, 54 minutes; back from Lomnice, škola 13:32, 37 minutes, without Unín and Hluboké Dvory.',
     leg(TIS, LOM, '12:36', sp=19), leg(LOS, TIS, '13:32', sp=20, lay=2), window=['12:30', '14:15']))

CUR = '333'; OSI = 'Osiky, točna'
line(CUR, [TIS, 'Šerkovice', LOM, OSI],
 'Tišnov – Lomnička – Šerkovice – Lomnice – Brumov – Osiky. To Osiky: Tišnov 13:07, 14:07, 15:07, 16:07 and 18:39, back from Osiky 12:03, 14:15, 15:11, 16:05 and 17:35. To Lomnice only: Tišnov 13:37, 14:37, 15:37, 17:07, back from Lomnice 14:05, 15:05, 16:00, 17:30 (by Lomnička, u Hamru). The Lomnice trips 12:19, 17:00, 18:07 and 19:00 are run by the 340 bus (through buses at Lomnice, náměstí): the line 340 + 333, every 120, on the card of 340 (the 12:19 at 13:00, 41 minutes later). The 12:37 to Lomnice has no bus of its own (the next one is the 13:07 to Osiky), and for the 19:39 to Lomnice 340 + 333 leaves 20 minutes later. The minutes do not repeat, so both are typed as they run. Off the pattern: Tišnov 12:07 to Lomnice (340 + 333 leaves 8 minutes before it) and its bus back from Lomnice 13:30 (it waits there an hour; 28 Sep working), on the stops of this line.',
 sim('333', 480, 'Tišnov – Lomnice – Osiky, točna, 48 minutes, at 13:07, 14:07, 15:07, 16:07 and 18:39; back 46 minutes at 12:03, 14:15, 15:11, 16:05 and 17:35 (the 15:11 by its own road, without Osiky village and Brumov). 2 buses.', leg(TIS, OSI, ['13:07', '14:07', '15:07', '16:07', '18:39'], lay=2), leg(OSI, TIS, ['12:03', '14:15', '15:11', '16:05', '17:35'], lay=2), window=['12:00', '19:30']),
 sim('333 Lomnice', 480, 'Tišnov – Lomnice, náměstí, 22 minutes, at 13:37, 14:37, 15:37 and 17:07; back 14:05, 15:05, 16:00 and 17:30, 17 to 21 minutes, by Lomnička, u Hamru (the 16:00 by Šerkovice and Lomnička, obecní úřad). One bus.', leg(TIS, LOM, ['13:37', '14:37', '15:37', '17:07'], notvia=[OSI]), leg(LOM, TIS, ['14:05', '15:05', '16:00', '17:30'], notvia=[OSI], stops_via=['Lomnička, u Hamru']), window=['13:00', '18:00']))

CUR = '335'; DRO, DRH = 'Dolní Rožínka, autobusová stanice', 'Drahonín'
line(CUR, [TIS, 'Kaly', DRH, DRO],
 'Tišnov – Předklášteří – Kaly – Olší – Drahonín – Dolní Rožínka: Tišnov 13:06 and :36 every hour from 14:36 to 18:36, in turn to Dolní Rožínka and only to Drahonín; back from Dolní Rožínka 12:35, 13:35, 14:35, 16:28 and 18:35, from Drahonín 16:04. The 14:35 goes round by Bukov and Moravecké Pavlovice. Simplified: every bus runs to Dolní Rožínka, every 60 with two rows; before 22 Dec this was two lines, one per bus, with 6 rows each.',
 sim('335', 60, 'Every 60, 2 buses: Tišnov, železniční stanice :36 – Drahonín – Dolní Rožínka, 43 minutes; back :35 by Bukov, Moravecké Pavlovice and Drahonín, 54 minutes (every stop the real trips call at; none of them calls at all of them).',
     leg(TIS, DRO, '14:36', core_to=DRH, sp=23, lay=2), leg(DRO, TIS, '14:35', stops=path(24)[:path(24).index('Olší') + 1] + [DRH] + path(24)[path(24).index('Olší'):], rt=54, lay=2), window=['12:30', '19:00']), anchor='15:00')

CUR = '336'; STR, SKR, DLS = 'Strážek', 'Skryje', 'Dolní Loučky, škola'
line(CUR, [TIS, DLS, 'Žďárec, náměstí', 'Vratislávka', STR, SKR],
 'Tišnov – Předklášteří – Dolní Loučky – Řikonín – Žďárec – Vratislávka – Strážek, and Tišnov – Dolní Loučky – Skryje: Tišnov :38 every hour, in turn to Skryje (13:38, 15:38, 17:38) and to Strážek (14:38, 16:38, 18:38), and 13:08 to Strážek; back from Strážek 12:41, 14:41, 15:41 and 19:41, from Vratislávka 12:21, from Skryje 14:02 and 16:37. Simplified: Strážek every 90 and Skryje every 120, two rows each; before 22 Dec this was two lines, one per bus, with 6 and 4 rows.',
 sim('336', 90, 'Every 90, 1 bus: Tišnov 13:08, 14:38 and so on – Dolní Loučky, škola – Žďárec – Vratislávka – Strážek, 37 minutes; back 13:51, 15:21 and so on, 40 minutes.',
     leg(TIS, STR, '14:38', core_to=DLS, sp=25, lay=2), leg(STR, TIS, '13:51', sp=26, lay=2), window=['12:00', '20:00']),
 sim('336 Skryje', 120, 'Every 120, 1 bus: Tišnov 13:38, 15:38 and so on – Horní Loučky – Skryje, 23 minutes; back 14:04, 16:04 and so on, 24 minutes.',
     leg(TIS, SKR, '13:38', sp=23, lay=2), leg(SKR, TIS, '14:04', sp=24, lay=2), window=['12:00', '20:00']), anchor='15:00')

CUR = '340'; BEL, DOU, MAN = 'Běleč, Křeptov', 'Doubravník, náměstí', 'Pernštejnské Jestřabí, Maňová'
line(CUR, [LOM, BEL, DOU, MAN],
 'Lomnice – Synalov – Ochoz u Tišnova – Běleč, and once on to Doubravník and Pernštejnské Jestřabí, Maňová. Four times the bus changes number at Lomnice, náměstí and runs on with its passengers: 340 12:02 from Běleč on as 333 12:19 to Tišnov, 340 16:50 on as 333 17:00, 333 18:07 from Tišnov on as 340 18:30, 340 18:50 on as 333 19:00 (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec): the line 340 + 333. Simplified: the through line runs every 120 with 4 rows, and the trip to Maňová is a line of its own; before 22 Dec this was one bus with 16 rows.',
 sim('340 + 333', 120, 'Every 120, 1 bus: Běleč, Křeptov 14:42, 16:42 and so on – Synalov – Lomnice, náměstí as 340, 17 minutes; on at 15:00, 17:00 as 333 to Tišnov, 21 minutes; back from Tišnov 15:59, 17:59 as 333, 22 minutes; on from Lomnice 16:22, 18:22 as 340 by Synalov to Běleč, 18 minutes. Passengers stay on at Lomnice.',
     leg(BEL, LOM, '16:42', notvia=[DOU], sp=8, lay=2), leg8('333', LOM, TIS, '17:00', lay=1, notvia=['Osiky, točna'], sp=44), leg8('333', TIS, LOM, '17:59', lay=2, notvia=['Osiky, točna'], sp=49), leg(LOM, BEL, '18:22', notvia=[DOU], lay=1, sp=15), window=['12:00', '20:00']),
 sim('340 Maňová', 480, '1 bus: Lomnice, náměstí 13:30 – Běleč – Doubravník, náměstí, 29 minutes; there the bus waits and goes on at 14:38 to Pernštejnské Jestřabí, Maňová, 5 minutes; back 14:56, 33 minutes.',
     leg(LOM, DOU, '13:30', sp=9, lay=2), leg(DOU, MAN, '14:38', sp=29, lay=2), leg(MAN, LOM, '14:56', sp=10, lay=2), window=['13:20', '15:40']))

CUR = '350'; RIK, MIL, BOR = 'Řikonín, železniční stanice', 'Milešín', 'Borovník'; VR1 = 'Vidonín, rozcestí 1.0'
line(CUR, [RIK, 'Žďárec, náměstí', BOR, MIL],
 'Řikonín – Žďárec – Borovník – Milešín: Řikonín 13:05, 14:55 (to Borovník only), 15:45 and 17:45; back from Milešín 12:31, 13:48 and 16:38, from Borovník 15:24. The roads differ by trip: round by Vidonín, Nová Ves and Heřmanov, by Vratislávka, or straight. Simplified: one line every 90 with two rows, both ways by Borovník, Vidonín and Heřmanov; before 22 Dec this was one line with 8 rows.',
 sim('350', 90, 'Every 90, 1 bus: Řikonín, železniční stanice 13:05, 14:35 and so on – Borovník – Vidonín – Heřmanov – Milešín, 43 minutes; back 13:50, 15:20 and so on by Heřmanov, Vidonín and Borovník, 41 minutes.',
     leg(RIK, MIL, '13:05', core_to=BOR, sp=11, lay=2), leg(MIL, RIK, '13:50', stops=path(10)[:path(10).index(VR1)] + path(16)[path(16).index(VR1):], rt=41, lay=2), window=['12:00', '20:00']))

CUR = '841314'; BYS, KTE = 'Bystřice nad Pernštejnem, Novoměstská', 'Kuřim, TE'
line(CUR, [BYS, 'Doubravník, náměstí', TIS, KTE],
 'Bystřice nad Pernštejnem – Rožná – Nedvědice – Doubravník – Borač – Tišnov – Kuřim, two pairs a day; a Kraj Vysočina licence crossing into this okres: Bystřice 4:14 and 16:14, Kuřim, TE 6:10 and 18:10.',
 sim('841314', 480, 'Bystřice 16:14 – Kuřim, TE (81 minutes), back 18:10 (81 minutes); the repeats at 0:14 and 8:14 have no real trip. One bus.', leg(BYS, KTE, '16:14'), leg(KTE, BYS, '18:10'), window=['16:00', '19:00']))

# ------------------------------------------------------------------------------------------------ east: Úzká, Bílovice, Šlapanice
CUR = '210'; BIL, BAB, HOS = 'Bílovice nad Svitavou, železniční stanice', 'Babice nad Svitavou, horní zastávka', 'Hostěnice, obecní úřad'
line(CUR, [BIL, 'Řícmanice', BAB, 'Ochoz u Brna, obecní úřad', HOS],
 'Bílovice nad Svitavou – Řícmanice – Kanice – Babice nad Svitavou every 20 minutes on the hour pattern :04 :34 :49 out and :22 :37 :52 back, and Bílovice – Ochoz u Brna – Hostěnice hourly (:20 out, :56 back). The Hostěnice bus goes on to Babice at :34 and back at :52, so it is one circuit with two buses, as the 28 Sep working runs it (each bus Hostěnice and then Babice, turning at Babice in 1 minute; at 16:52 another bus takes over, the model keeps the same bus). Approximate (named) outside the typed hours: Bílovice 13:04 stands for the 13:19 (15 minutes), the 13:49 runs only to Ochoz u Brna, the 14:22 from Babice stands for the 14:22 from Ochoz u Brna, the 13:22 for the 13:17 from Babice; on the circuit the 17:20 runs only to Ochoz u Brna and the 18:56 stands for the 19:08 from Hostěnice. In the game the 19:04 from Bílovice, the 13:37, 18:37, 19:22 and 19:37 from Babice, the 13:20 and 17:56 to and from Hostěnice and the 13:34 / 13:52 Babice round have no real trip. Off the pattern: Bílovice 12:19, 13:19, 12:49 to Hostěnice and its bus back 13:36 from Hostěnice, Babice 12:17, 13:17 and 14:07, Ochoz u Brna 18:07.',
 sim('210', 60, 'Bílovice – Babice, horní zastávka, 17 minutes, at :04 and :49; back 19 minutes at :22 and :37. Typed for 14:30-18:30. Two buses.', leg(BIL, BAB, ['15:04', '15:49']), leg(BAB, BIL, ['15:22', '15:37']), window=['14:30', '18:30']),
 sim('210 Hostěnice', 60, 'Bílovice – Ochoz u Brna – Hostěnice (:20, 27 minutes), back (:56, 30 minutes), then Bílovice – Babice (:34) and back (:52), turning at Babice in 1 minute as the real buses do. Typed for 14:00-17:00 (the Babice round every hour to 18:52). Two buses; with the Babice trips as a line of their own and Hostěnice apart, 3 + 2 = 5 buses.',
     leg(BIL, HOS, '15:20'), leg(HOS, BIL, '15:56'), leg(BIL, BAB, '15:34'), leg(BAB, BIL, '15:52'), window=['14:00', '17:00']), anchor='15:30')

CUR = '701'; UZK, MLO, POZ, HCH, POS = 'Brno, Úzká', 'Mokrá-Horákov, lom', 'Pozořice, náměstí', 'Hostěnice, chaty', 'Pozořice, škola'
line(CUR, [UZK, 'Mokrá-Horákov, cementárna rozcestí', MLO, HCH, POZ],
 'Úzká – Slatina – Velatice – Mokrá-Horákov, then to three ends: Mokrá-Horákov, lom, Hostěnice, chaty and on through Hostěnice and Pozořice, Jezera to Pozořice. Out of Úzká about every 15 minutes in the afternoon: :21 and :51 to Mokrá-Horákov, lom, :36 mostly to Hostěnice, :06 mostly to Pozořice; back at no fixed minute. The 13:14 from Úzká to Pozořice, škola (702) runs on as 701 at 13:52 and that bus then runs the 15:06 to Pozořice: line "702 + 701". Simplified: one line every 60 to each end, two rows each; before 22 Dec this was six lines, one per bus, with 4 and 6 rows.',
 sim('701 Mokrá', 60, 'Every 60, 2 buses: Úzká :51 – Mokrá-Horákov, cementárna – Mokrá-Horákov, lom, 35 minutes; back :10, straight, 34 minutes.',
     leg(UZK, MLO, '15:51', notvia=[HCH], sp=41, lay=2), leg(MLO, UZK, '16:10', starts=True, sp=78, lay=2), window=['14:45', '18:15']),
 sim('701 Hostěnice', 60, 'Every 60, 2 buses: Úzká :36 – Mokrá-Horákov, cementárna – Hostěnice, chaty, 41 minutes; back :32 the same road, 45 minutes.',
     leg(UZK, HCH, '15:36', notvia=[POZ], sp=51, lay=2), leg(HCH, UZK, '14:32', starts=True, sp=66, lay=2), window=['12:30', '16:40']),
 sim('701 Pozořice', 60, 'Every 60, 2 buses: Úzká :06 – Mokrá-Horákov, cementárna – Hostěnice – Pozořice, škola, 55 minutes; back :03 the same road, 58 minutes.',
     leg(UZK, POS, '16:06', core_to=POZ, stops=path(189) + [POS], rt=55, skip=['15:06'], lay=2), leg(POS, UZK, knot=POZ, knot_at=['15:05'], knot_rt=2, sp=30, lay=2), window=['13:50', '19:00']),
 sim('702 + 701', 480, 'One bus, as the 28 Sep working runs it: Úzká 13:14 – Pozořice, škola as 702, on at 13:52 as 701 back to Úzká through Hostěnice (passengers stay on; IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec); then 701 15:06 through Mokrá-Horákov and Hostěnice to Pozořice, náměstí, where the real trip ends; then back to Úzká without passengers (30 minutes, as 702 takes; assumed). The 13:14 is no slot of 702.',
     leg8('702', UZK, 'Pozořice, škola', '13:14', notvia=['Viničné Šumice, točna']), one('Pozořice, škola', UZK, '13:52'), one(UZK, POZ, '15:06'), empty(POZ, UZK, 30, 'empty to Brno, Úzká, no stops, 30 minutes as 702 takes (assumed)'), window=['13:00', '17:00']))

CUR = '702'; VS = 'Viničné Šumice, točna'
line(CUR, [UZK, 'Šlapanice, Bedřichovice, rozcestí', 'Tvarožná', POZ, VS],
 'Úzká – Slatina – Šlapanice, Bedřichovice – Jiříkovice – Tvarožná – Sivice – Pozořice – Kovalovice – Viničné Šumice, every 15 minutes from Úzká in the afternoon: by Pozořice, Jezera (46 minutes) at 13:44, 14:44, 15:14, 15:44, 16:14, then 17:24, 17:46, 18:16, 18:46; straight (43 minutes) at 14:14, 14:29, 14:59, 15:29, 15:59, 16:29, 17:04. Back from Viničné Šumice, točna at no fixed minute: through Kovalovice (41 minutes) 13:26, 15:14, 16:14, 16:29, 16:51, 17:13, fast without Kovalovice (35 minutes) 14:20, 14:35, 15:05, 15:35, 15:50, by Pozořice, škola 13:54, by Pozořice, Jezera 17:58; past Pozořice, náměstí mostly at :10 :25 :40 :55 (the 16:10 starts at Pozořice). The stop lists are those of the majority (out by Jezera, back through Kovalovice). Typed with each road at its own real minutes (every 480), the line would need 9 buses (by Jezera / through Kovalovice 8 + 8 trips, 5 buses; straight / fast 5 + 5, 4 buses), so it stays every 15. Short trips Úzká – Pozořice (13:59, 16:44; back 13:17) are off the pattern, on the stops of this line. The 13:14 from Úzká to Pozořice, škola runs on as 701 (13:52): on the card of 701, line "702 + 701".',
 sim('702', 15, 'Úzká – Viničné Šumice, 46 minutes by Pozořice, Jezera; back timed at Pozořice, náměstí (:10 :25 :40 :55), 41 minutes through Kovalovice. Seven buses. Approximate: of the slots in 12:00-20:00, Úzká 12:14, 12:29, 12:44, 12:59, 13:14, 13:59, 16:44, 16:59, 17:14, 17:29, 17:59, 18:29, 18:59, 19:29, 19:59 and Viničné Šumice 12:14, 12:29, 12:44, 12:59, 13:14, 13:44, 13:59, 14:44, 16:44, 16:59, 17:29, 17:44, 17:59, 18:14, 18:29, 18:44, 18:59, 19:14, 19:29, 19:44, 19:59 (past Pozořice 11 minutes later) have no real trip within 3 minutes (36 of 64); exact would need 9 buses.',
     leg(UZK, VS, '15:14', stops_via=['Pozořice, Jezera']), leg(VS, UZK, knot=POZ, knot_at=['15:10'], knot_rt=11, sp=106)), anchor='15:00')

CUR = '710'; SLA, BLA = 'Šlapanice, Riegrova', 'Blažovice, hostinec'
line(CUR, [SLA, 'Jiříkovice', BLA],
 'Šlapanice – Ponětovice – Jiříkovice – Blažovice, every 30 minutes: Šlapanice :07 and :37 (12:39 to 17:07, 18:06, 19:07), Blažovice :21 and :51 (12:54 to 17:21, 18:20, 19:24; the :51 skips Ponětovice). One bus turning at Blažovice in the same minute. Approximate (named): Šlapanice 13:37 stands for the 13:44 and Blažovice 13:51 for the 13:58 (7 minutes); in the evening the 17:37 and 18:37 from Šlapanice run only to Jiříkovice (17:45 and 18:45 back from there), so the 17:51 and 18:51 from Blažovice have no real trip. Off the pattern: Šlapanice 12:07 (11:54), Blažovice 12:21 (12:09).',
 sim('710', 30, 'Šlapanice, Riegrova – Blažovice, 14 minutes, at :07 and :37; back 14 minutes by Ponětovice at :21 and :51 (the :51 skips Ponětovice, 9 minutes). Typed for 14:00-17:30. One bus; it turns at Blažovice at once and at Šlapanice in 2 minutes, as in the timetable.',
     leg(SLA, BLA, '15:07', lay=2), leg(BLA, SLA, '15:21', lay=0, sp=36), window=['14:00', '17:30']))

# ------------------------------------------------------------------------------------------------ coaches
CUR = '721330'; FLO, TRB = 'Praha, ÚAN Florenc', 'Třebíč, autobusové nádraží'
OSV = 'Oslavany, autobusová stanice'
line(CUR, [OSV, IVA, TRB, 'Jihlava, autobusové nádraží', FLO],
 'Coach 330 Oslavany – Ivančice – Moravský Krumlov – Hrotovice – Třebíč – Jihlava – Humpolec – Praha, run by Autoexpres CZ, Monday to Friday: Oslavany 5:00 to Praha and back 15:20, and half of the line, Třebíč 13:30 to Praha and back 18:30. On Saturday and Sunday the coaches run at other times, which have no slot. Timetable from 2 January 2027.',
 sim('330 Oslavany', 480, 'Oslavany, autobusová stanice 5:00 (13:00) – Třebíč – Jihlava – Praha, ÚAN Florenc, 240 minutes; back 15:20, 220 minutes. 2 buses: a coach stands 2 hours at Oslavany.',
     leg(OSV, FLO, '5:00', lay=2), leg(FLO, OSV, '15:20', lay=2), window=['12:00', '20:00']),
 sim('330 Třebíč', 480, 'Třebíč, autobusové nádraží 13:30 – Jihlava – Praha, ÚAN Florenc, 160 minutes; back 18:30, 147 minutes. 1 bus.',
     leg(TRB, FLO, '13:30', starts=True, lay=2), leg(FLO, TRB, '18:30', notvia=[IVA], lay=2), window=['12:00', '20:00']))

CUR = '721345'; DN, HKT = 'Brno, Dolní nádraží', 'Hradec Králové, Terminál HD'
line(CUR, [DN, HKT],
 'Coach Brno – Hradec Králové – Trutnov – Pec pod Sněžkou (Brno end on this sheet). Every day one trip from Brno, Dolní nádraží at 16:00 to Hradec Králové (code R: seat reservation); back only on Fridays (trip 808) and Sundays (810), so on a Tuesday nothing comes back.',
 sim('721345', 480, 'Brno, Dolní nádraží 16:00 – Hradec Králové, Terminál HD, 177 minutes, then back empty (177 minutes, as the way out). One coach.', leg(DN, HKT, '16:00'), empty(HKT, DN, 177, 'empty to Brno, no stops, as long as the trip out'), window=['15:30', '19:30']))

CUR = '314'; PRE = 'Kuřim, Prefa'
line(CUR, [TIS, 'Čebín, rozcestí 0.5', 'Kuřim, TOS', PRE],
 'Tišnov – Hradčany – Čebín – Drásov – Kuřim, Prefa, a works line at the shift times: Tišnov 5:23, 13:23, 21:13 (4:53 extra), Kuřim, Prefa 5:55, 14:07, 22:08 (14:47 extra).',
 sim('314', 480, 'Tišnov – Kuřim, Prefa, 27 minutes, at 13:23 (5:23; the 21:13 is 10 minutes early); back 14:07, 29 minutes (22:07; the 5:55 is 12 minutes early). Every 480, as the shifts. One bus.', leg(TIS, PRE, '13:23'), leg(PRE, TIS, '14:07'), window=['13:00', '15:00']))

c['unmodelled'] = {
 '726048': 'Two morning trips Kobylnice – Prace – Kobylnice (7:12, 7:18), BORS buses of Brno city line 48, which is on the Brno buses sheet (licence 727048). No afternoon service; Prace is on 48 there.',
 '334': 'Two morning trips Tišnov – Borač – Tišnov (6:44, 7:04). No afternoon service; Borač and Doubravník are on 841314 here.'
}
CUR = '154'
c['coverage_exceptions'] = {
 'Borkovany': 'One afternoon trip of 612 (Boleradice 14:17). Line 109 (Břeclavsko · Hodonínsko sheet) stops here every 30 to 60 minutes all day.',
 'Borkovany, Tomášov': 'The same 612 trip (14:17); Borkovany is on 109 (Břeclavsko · Hodonínsko sheet).',
 'Malešovice, obecní úřad': 'Two 512 trips (13:30 on from Kupařovice, back 14:40). Line 164 (Znojemsko sheet) stops here about every 30 minutes all afternoon.',
 'Lesní Jakubov': 'One afternoon trip of 430 (Ivančice 13:41). Line 457 (Třebíčsko sheet, not on the site yet) stops here at 14:07.',
 'Brno, Zetor - smyčka': 'One 702 trip (14:18) starts here; the Brno buses stop at Zetor - silnice.',
 'Kuřim, škola Jungmannova': 'The first stop of one 312 trip (13:48); a Kuřim town stop 5 minutes before the railway station.',
 'Modřice, Agropodnik': 'One 511 trip (15:11) to Modřice, smyčka.',
 'Modřice, uhelné sklady': 'The same 511 trip (15:11).',
 'Moravské Bránice, u hřbitova': 'On the two Ivančice – Ořechov trips of 154 (13:59, 15:17); Moravské Bránice, železniční stanice and škola are on 154, Silůvky and Ořechov on 510.',
 'Dolní Kounice, Nové Kounice': 'On the two Dolní Kounice – Ivančice trips of 154 (13:10, 13:57); the other Dolní Kounice stops are on 154 and 512. A line of its own for the two trips, two rows every 480, would take 1 bus and serve u Machových too.',
 'Dolní Kounice, u Machových': 'The same two 154 trips (13:10, 13:57).',
 'Klobouky u Brna, Bohumilice': 'A stop of 610 (Vyškovsko sheet), read here only for the line 151 + 610, whose trips do not call there. On line 541 (Břeclavsko · Hodonínsko sheet), as the Vyškovsko sheet says.'}
c['owner_checks'] = [
 ['Stops on one or two trips only', 'Kuřim, škola Jungmannova; Modřice, Agropodnik and uhelné sklady; Moravské Bránice, u hřbitova; Dolní Kounice, Nové Kounice and u Machových are left without a line: each is a town or roadside stop whose other stops are on lines here, served by one or two afternoon trips.',
  'A line every 480 for each group of trips, one bus each: 312 Kuřim, škola (13:48), 511 Agropodnik (15:11), 154 Ořechov (13:59, 15:17), 154 Nové Kounice (13:10 / 13:57): 4 buses.'],
 ['105', 'Every 60 and the shift line. 13 of 22 real trips have a bus within 10 minutes; the others are 15 to 30 minutes off. Pohořelice – Mikulov has 10 real buses from 12:00 to 20:00 and 8 typed; the gap is one way only, out of Brno in the afternoon (back 8 and 8). At the shift change two buses run at once (Brno 13:05 and 13:06, back 14:32 and 14:37), here one.',
  'every 45: 4 buses (here 3, and 1 on the shift line either way).'],
 ['One bus fewer', 'These single trips have no bus of their own; every stop of theirs has other buses. 161: Bohunice 13:17 and Popůvky 14:55 to Bohunice. 314: Kuřim, Prefa 14:47. 335: the 13:06 from Tišnov goes by Dolní Loučky, škola. 340: the 13:28 from Lomnice, škola starts at náměstí. 431: the 13:40 from Ivančice, škola starts at náměstí. 501: Ořechov 15:42 to Nebovidy. 512: the 16:00 from Modřice ends at Dolní Kounice, not at Kupařovice. 612: the 16:57 from Boleradice goes by Jalovisko, not straight by Nesvačilka. 702: the 13:29 from Úzká goes by Pozořice, škola.',
  'a line every 480 for each of them, 1 bus each.'],
 ['151', 'The long line every 60: all its real minutes are kept (Jírova :15, Židlochovice :56, Kobylnice :42), but the real buses run in turn to Židlochovice, Měnín, Sokolnice and Kobylnice, not all the way every hour. At 13:15 the 151 + 610 bus leaves Jírova too. The 15:31 from Židlochovice to Měnín is 25 minutes off.',
  'every 90 to Židlochovice: 2 buses (here 3), but every second bus at the minute of 151 Kobylnice.'],
 ['153', 'Every 60: all real minutes from Ivančice (:00) and past Zastávka to Ivančice (:19); from Tišnov the 13:16 and 15:16 leave 10 minutes early. After 16:00 the real buses from Ivančice end at Zastávka or Říčany, here all run to Tišnov, and all go round by Veverské Knínice, horní konec. No real bus: 153 Říčany 16:30 from Ivančice.',
  'without 153 Říčany, one bus an hour: 4 buses (here 5), one or two trips fewer than in reality between Ivančice and Zastávka.'],
 ['165', 'Every bus to Hustopeče goes through the centre of Velké Němčice, 5 minutes longer than the real ones from 15:24 on.',
  'by the main road: also 3 buses, and no bus from the centre to Hustopeče (really three).'],
 ['163', 'Every 60: all real minutes from Tišnov; from Velká Bíteš the 15:30 and 16:30, the 14:25 and 18:25 are 5 and the 12:53 23 minutes off. The 13:08, 14:25 and 18:25 also call at Velká Bíteš, PBS, here none does.',
  'every 90, 5 departures each way, most of them about 30 minutes off: 2 buses (here 3).'],
 ['303', '303 Hvozdec comes back by turns by Mečkov and by Hvozdec: together with 303 there are 12 buses back by Mečkov for 9 real ones, and 4 by Hvozdec for 3. The real 12:15 and 17:15 by Hvozdec are 30 minutes from a bus.',
  '303 Hvozdec every 60 on two rows, both ways by Hvozdec: also 1 bus, and by Mečkov 8 buses back for 9 real ones.'],
 ['304', 'Every 30 all day; the real buses keep that from 13:38 to 18:08, before and after it they are about hourly and up to 15 minutes off. All buses go by both Kuřim, Prefa and TE, as the 14:03, 14:33 and 18:03 from Podlesí do; the other real ones go by one of them or straight, 2 to 9 minutes shorter.',
  'each bus as it really runs: four lines of 5 to 7 rows, 4 buses (here 4).'],
 ['311', 'Every bus runs on from Kuřim, železniční stanice to Prefa; in reality the 13:09 and 14:09 do (the 17:09 to TE), and back the 14:13 (the 18:13 from TE). The 14:39 from Tišnov is 30 minutes off.',
  'end at the railway station: also 2 buses.'],
 ['312', 'Every bus from Tišnov runs on from Kuřim, železniční stanice to TE (in reality five each way go on to TOS or TE), all go through Úsuší (about half do), and the buses to Lažánky run on to Braníškov (two do, and one back). 23 of 28 real trips have a bus within 10 minutes; the others are 15 to 30 minutes off, and the 13:48 from Kuřim, škola Jungmannova starts at the railway station.',
  'end at the railway station and at Lažánky: also 5 buses, and 1 for Svatoslav.'],
 ['321', '321 + 320 every 60, at the real minutes. The real 320 from Čebín 12:30 and 18:30 and from Sentice 14:24 and 16:24 end at Malhostovice, Nuzířov, one stop before Lipůvka. No slot: Skalička 12:07 and Drásov 19:54 to Sentice.',
  '321 and 320 apart, two rows each: 4 buses (here 3).'],
 ['331', 'Every 60; out all real minutes but the 12:47 (10 minutes), back the 17:20 and 18:20; the 13:10 is 10 and the 15:40 20 minutes off. The 17:20 and the 18:20 really run straight by Vohančice, Závist, where 312 stops every hour. The 13:57 goes only to Pejškov, not on to Deblín, and its way back (14:41 from Deblín) has no bus of 331.',
  'the real minutes and a line to Deblín of its own: 3 buses (here 1).'],
 ['332', 'Every 90 to Rašov; 9 of 12 real trips have a bus within 10 minutes, the others are 17 to 30 minutes off. All buses go back by Unín and Hluboké Dvory, 12 minutes longer than the real way back from Rašov. The school trip to Lomnice is typed at its real minutes.',
  'the real minutes: three lines, 4 buses (here 2).'],
 ['335', 'Every 60: all real minutes but the 13:06 (30 minutes) and the 16:28 (7). All buses run to Dolní Rožínka (the 15:36 and 17:36 really end at Drahonín) and go back by Bukov, Moravecké Pavlovice and Drahonín, 8 minutes longer.',
  'the real minutes, two lines every 480: 4 buses (here 2).'],
 ['336', 'Strážek every 90, Skryje every 120. 8 of 15 real trips have a bus within 10 minutes; the others are 20 to 40 minutes off. The 19:38 really ends at Dolní Loučky, škola.',
  'the real minutes, two lines every 480: 4 buses (here 2).'],
 ['340', 'The through line every 120: the real 16:30, 16:50, 17:00, 18:07, 18:30, 18:50 and 19:00 are kept within 8 minutes; the 12:02, 15:30 and 16:12 of 340 are 30 to 52 minutes off. The trip to Maňová is typed at its real minutes.',
  'the real minutes: three lines, 4 buses (here 2).'],
 ['350', 'Every 90. 3 of 8 real trips have a bus within 10 minutes, the others are 11 to 20 minutes off. The 14:55 and 15:24 really turn at Borovník, and the 15:45 also calls at Vratislávka.',
  'the real minutes, two lines every 480: 2 buses (here 1).'],
 ['401', '401 Javůrek is typed at the real minutes. The 14:12 ends at Javůrek; the real one goes on from Domašov to Velká Bíteš (the next bus there is the 14:42). The 17:41 from Javůrek has no real bus.',
  'only the four real trips to Domašov and from Javůrek: 2 buses (here 1).'],
 ['402', 'Every 60 to each end, together every 30 to Říčany: there every real trip has a bus within 5 minutes. The 13:32 and 17:32 to Veverské Knínice and the 15:47 from there have it only to or from Říčany; the next bus of the whole road runs 30 minutes later. All buses from Veverské Knínice go by the Masarykův okruh, 7 minutes longer than most real ones.',
  'the real minutes, two lines of two rows every 480: 4 buses (here 3).'],
 ['403', 'The short trips Troubsko 13:14 and 13:59 by Popůvky to Omice and 14:49 to Popůvky have no line; Popůvky has 161 and 402.',
  'a line every 480 with the three trips, 1 bus.'],
 ['411', 'The shuttle every 60: the 13:13, 15:13, 15:21 and 19:58 are 15 to 30 minutes off. The trips to and from Velká Bíteš are typed at the real minutes and on the real roads.',
  'the shuttle at its real minutes: 5 buses in all (here 3).'],
 ['420', '420 Velká Bíteš is typed at the real minutes and roads. 420 Zálesná Zhoř every 90 stands for the real 13:31, 14:19, 15:19, 17:19 and 19:19. 14 of 18 real trips have a bus within 10 minutes; the others are 11 to 42 minutes off.',
  'the real minutes for all: 5 buses (here 3).'],
 ['421', 'Every 30, at the real minutes: 16 departures for 10 real ones. No real bus, for example, from Zastávka at 16:19, 17:19 and 18:19 or from Lukovany at 17:15. The 18:49 and 19:03 really turn at Zbýšov.',
  'every 60, 1 bus (here 2), without the :49 from Zastávka and the :45 from Lukovany.'],
 ['423', 'The long line and the line to Tetčice every 90, the school trip exact. 22 of 31 real trips have a bus within 10 minutes; the others are 25 to 30 minutes off.',
  'the real minutes, four lines of two rows every 480 beside the two through lines: 10 buses (here 5).'],
 ['430', 'Every bus from Ivančice goes through Sudice; of the real ones the 12:41, 13:41 and 14:41 do, the later ones do not.', 'past Sudice: also 3 buses, and no bus from the village to Zastávka.'],
 ['501', 'Nebovidy every 30: the :52 out and the :04 back as in reality, the second bus of the hour 5 to 15 minutes off.',
  'every 60 to Nebovidy: also 1 bus, 8 of the 11 to 12 trips.'],
 ['510', 'Every bus runs on from Ořechov to Radostice; really five of eight do, and two of four back past Ořechov start at Radostice.', 'to Ořechov only: also 2 buses, and Silůvky, Prštice and Radostice then have 8 buses each way for 9 real ones.'],
 ['511', 'The bus from Rajhrad to Popovice leaves 2 minutes early, so that one bus is enough. The real 13:22 from Popovice ends at Rajhrad, hospic, 2 minutes from the station where the typed one ends. No slot: Modřice, Agropodnik 15:11.',
  'Rajhrad at the real 12:58 and 14:13: 2 buses (here 1).'],
 ['514', 'Rajhrad, hospic has only 511 Popovice, on its way out. The 13:51 and the 14:10 from there, the 13:44 from Opatovice and the 14:02 from Rajhradice to it start or end at the railway station here, 2 to 3 minutes away.',
  'a line every 480 to the hospic, 1 bus.'],
 ['520', 'At 13:26 two buses leave Židlochovice, the hourly one and 520 Vranovice. The real 14:00 to Přísnotice and the 14:15 back have no slot.',
  '520 every 60 on to Vranovice, 1 bus fewer; back past Přísnotice it then runs at :00, not at the real :45.'],
 ['528', 'Every 30, at the real minutes from 14:17 to 17:28; the others are 5 to 10 minutes off. The 13:08 goes only to Blučina, not on to Měnín.',
  'every 480 with 8 real departures each way, as before 22 Dec: also 1 bus.'],
 ['701', 'Every 60 to each end. 26 of 39 real trips have a bus to their own end within 10 minutes; the others are 11 to 30 minutes off. The buses to Pozořice run to škola, 3 minutes past náměstí, where most real ones end. All buses but those back from Mokrá-Horákov, lom go by Mokrá-Horákov, cementárna; of the real ones about half do. At 15:06 the 702 + 701 bus leaves Úzká for Pozořice too.',
  'the real minutes, three lines every 480: 10 buses (here 6).'],
 ['721330', 'Every Monday to Friday coach is typed; the Saturday and Sunday ones have no slot. No real coach: Oslavany 13:00 (the 5:00 repeated).',
  'only the coaches Praha – Oslavany, without those that turn at Třebíč: 2 coaches (here 3).']]
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs the timetable of Tuesday 15 December 2026. IDS JMK marks most of its licences of this sheet as diversion timetables (objízdný JŘ) valid all year; they are the timetables in force.'],
 ['in', '504 and 154 diversion timetables until 31 March 2027', '504 (Rajhrad – Syrovice – Ledce – Pohořelice) and 154 (Ivančice – Dolní Kounice – Židlochovice) run on diversion timetables valid from 13 December 2026 to 31 March 2027; they are modelled as they run.'],
 ['in', 'Coach 330, 509 and 511 from January 2027', 'These three cards run the timetables of Tuesday 12 January 2027: 330 from and to Oslavany (from 2 January); 509 and 511 with some trips changed at Modřice, all of 511 by BDS-BUS and ČSAD Kyjov Bus (from 1 January).'],
 ['out', 'Line 407 (Troubsko – Omice)', 'It ended on 12 December 2026; its Omice trips are now 403.'],
 ['out', 'Licences 729511 and 729514', 'Their trips moved to the other licences of 511 and 514 on 13 December 2026.']]

# ================================================================================================ (more groups above this line)
c['lines'] = LINES
c.setdefault('unmodelled', {}); c.setdefault('coverage_exceptions', {}); c.setdefault('owner_checks', []); c.setdefault('network_state', [])
# 721345 is left out (22 Dec 2026): no coach recorded on it since December 2024. 721330 is on the sheet since then (its coaches are known).
COACH_LATER = {
 '721345': 'Coach Brno, Dolní nádraží – Hradec Králové (daily 16:00; back on Fridays and Sundays): no coach has been recorded on it since December 2024, so it seems not to run.'}
COACH_NAME = {'721345': 'the coach Brno – Hradec Králové (721345)'}
for k, t in COACH_LATER.items():
    if k in LINES: del LINES[k]
    c.setdefault('unmodelled', {})[k] = t
    for t_ in T.get(k, []):              # its stops that no other line serves in the afternoon get the reason on the Left out list
        for s_ in t_['S']: c.setdefault('coverage_exceptions', {}).setdefault(s_, 'A stop of %s, which is left out (below); no other line of this sheet stops here.' % COACH_NAME[k])
c['lines'] = LINES
# the wording of a designed extra bus (kraj/roster.py reads it): 302's recorded DPMB buses are used, 7537 on 302 and 7539 on a Brno buses card
c['extra_bus_why'] = {'302 U Luhu': 'extra bus: the DPMB buses recorded on 302 are used (7537 on 302, 7539 on a Brno buses card) and {op} has no free bus '
                                    'left in the register, so one designed bus: one more {ty}, its commonest type'}
# Card texts after the 2-minute turns (19 Dec 2026): the bus counts and the same-minute turns the cards named
TXT2 = {
 ('151', '151 Kobylnice'): [('The bus turns at Kobylnice in the same minute, as in the timetable.', 'The timetable turns the bus at Kobylnice in the same minute; with 2 minutes there the line takes two buses.'), (' One bus.', '')],
 ('154', '154 Medlov'): [('the bus turns at Medlov in the same minute, as in the timetable.', 'the timetable turns the bus at Medlov in the same minute; with 2 minutes there the line takes two buses.'), (' One bus.', '')],
 ('404', '404 + 510'): [('The bus stays at Radostice 11 minutes on the way out and leaves at once on the way back, as the real one does.', 'The bus stays at Radostice 11 minutes on the way out; on the way back the timetable has it leave at once (one vehicle block at 14:29 and 17:29, not at 15:29 and 16:29), and with 2 minutes there the line takes four buses.'), (' Three buses.', ' Four buses.')],
 ('504', '504'): [(' Two buses.', ' Three buses.')],
 ('504', None): [('The bus turns at Pohořelice in the same minute, as in the timetable.', 'The timetable turns the bus at Pohořelice in the same minute; with 2 minutes there the line takes three buses.')],
 ('509', '509 Modřice'): [(' Two buses.', ' Three buses: at CTP DHL the bus waits at least 2 minutes (the typed minutes leave it none; the real buses wait half an hour).')],
 ('710', '710'): [('One bus; it turns at Blažovice at once and at Šlapanice in 2 minutes, as in the timetable.', 'Two buses: the timetable turns one bus at Blažovice at once and at Šlapanice in 2 minutes; with 2 minutes at Blažovice too one bus is not enough.')],
 ('710', None): [('One bus turning at Blažovice in the same minute.', 'In the timetable one bus turns at Blažovice in the same minute; with 2 minutes there the line takes two.')],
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
 ('151', '151 Kobylnice', 1, 'Kobylnice, obecní úřad'),
 ('154', '154 Medlov', 1, 'Medlov'),
 ('404', '404 + 510', 3, 'Radostice, kostel'),
 ('504', '504', 1, 'Pohořelice, náměstí'),
 ('509', '509 Modřice', 0, 'Modřice, CTP DHL'),
 ('710', '710', 1, 'Blažovice, hostinec')]
for L_, sn_, i_, fr_ in TURN2:
    g_ = next(x for x in LINES[L_]['sim'] if x['name'] == sn_)['legs'][i_]
    assert g_['fr'] == fr_ and not g_.get('untimed'), (L_, sn_, i_, g_['fr'])
    g_['lay'] = 2
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)     # no version history on the page (kb/rules/sheet-wording.md)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

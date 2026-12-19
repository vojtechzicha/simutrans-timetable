"""The line designs of the Brno-venkov sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 (18 Dec 2026, timetable of Tue 15 Dec 2026), the same way as Svitavsko and Pardubicko;
the reasoning is in method-check-2026-12-18.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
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
 'Hourly Zoologická zahrada – Žebětín – Popůvky – Troubsko – Bohunice: Zoologická zahrada :51 (12:51 to 18:51), Bohunice :47 (13:47 to 17:47). From 14:07 to 18:07 one bus an hour goes from Bohunice only to Popůvky and Troubsko, Veselka and runs on there as 402 back to Bohunice (:23): that is the line 161 + 402. Off the pattern: Bohunice 13:17 (the bus of the 12:21 from Zoologická zahrada; it ends there), 12:17, and the evening 18:27 and 19:27 (the 18:47 slot stands for the 18:27, 20 minutes late); Zoologická zahrada 12:21. Approximate: the 161 + 402 slot 19:07 from Bohunice has no real trip to Troubsko, Veselka; the real 19:07 from Bohunice goes to Veverské Knínice as 402, and the real trip is typed on 402 Říčany.',
 sim('161', 60, 'Zoologická zahrada – Bohunice, 32 minutes, at :51; back 33 minutes at :47. Typed for 13:30-18:30; the 18:47 from Bohunice stands for the real 18:27 (20 minutes late). Two buses.',
     leg(ZOO, BOH, '15:51'), leg(BOH, ZOO, '15:47'), window=['13:30', '18:30']),
 sim('161 + 402', 60, 'Bohunice – Popůvky – Troubsko, Veselka as 161 at :07, on as 402 back to Bohunice through Troubsko, Kovopodnik at :23: the same bus, passengers stay on (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec). It runs 14:07 to 18:23; the repeats outside have no real trip. One bus.',
     leg(BOH, VES, '15:07', notvia=[ZOO]), leg8('402', VES, BOH, '15:23', starts=True), window=['14:00', '18:30']))

CUR = '402'; VK = 'Veverské Knínice, horní konec'
line(CUR, [BOH, VES, 'Říčany', VK],
 'Bohunice – Troubsko – Popůvky – Omice – Ostrovačice – Říčany – Veverské Knínice. Out of Bohunice to Veverské Knínice 13:32, 14:02, 15:02, 16:02, 17:02, 17:32, 19:07 and to Říčany only 13:07, 14:32, 15:32, 16:32, 18:32; back from Veverské Knínice 13:17, 14:17, 15:17, 15:47, 18:18 and from Říčany 14:58, 16:28, 17:28, 18:58. No minute repeats both ways, so each of the three buses is a Simutrans line with its afternoon as it runs (IDS JMK vehicle working of 28 Sep 2026, the same trips on 15 Dec). Each trip keeps its own road: some go round by Ostrovačice, Veveří and the Automotodrom, the 15:17 also by the Masarykův okruh and Tribuna B. Off the pattern: 13:07 to Říčany and 17:02 to Veverské Knínice (on the stops of this line). The Troubsko, Veselka trips (:23) are the way back of 161 + 402.',
 sim('402', 480, 'One bus: Bohunice 14:02 to Veverské Knínice, back 15:17 by the Masarykův okruh and Tribuna B, 16:02 to Veverské Knínice; then back to Bohunice without passengers (34 minutes, as the trip out; the real bus ends there: assumed).',
     one(BOH, VK, '14:02'), one(VK, BOH, '15:17'), one(BOH, VK, '16:02'), empty(VK, BOH, 34, 'empty to Bohunice, no stops, 34 minutes as the trip out (assumed: the real bus ends at Veverské Knínice)'), window=['14:00', '17:00']),
 sim('402 Říčany', 480, 'One bus, as the 28 Sep working runs it: Veverské Knínice 13:17 to Bohunice, 14:32 to Říčany, back 14:58; 15:32 to Říčany, back 16:28; 17:32 to Veverské Knínice by the Automotodrom, back 18:18; 19:07 to Veverské Knínice, where it waits for its next 13:17.',
     one(VK, BOH, '13:17'), one(BOH, 'Říčany', '14:32'), one('Říčany', BOH, '14:58'), one(BOH, 'Říčany', '15:32'), one('Říčany', BOH, '16:28'), one(BOH, VK, '17:32'), one(VK, BOH, '18:18'), one(BOH, VK, '19:07'), window=['13:00', '19:30']),
 sim('402 Veverské Knínice', 480, 'One bus: Bohunice 13:32 to Veverské Knínice by the Automotodrom, back 14:17; 15:02 to Veverské Knínice, back 15:47; 16:32 to Říčany, back 17:28; 18:32 to Říčany, back 18:58.',
     one(BOH, VK, '13:32'), one(VK, BOH, '14:17'), one(BOH, VK, '15:02'), one(VK, BOH, '15:47'), one(BOH, 'Říčany', '16:32'), one('Říčany', BOH, '17:28'), one(BOH, 'Říčany', '18:32'), one('Říčany', BOH, '18:58'), window=['13:00', '19:30']))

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
 'Modřice – Želešice – Hajany – Ořechov – Silůvky – Prštice – Radostice, two buses an hour. Modřice :47 and Radostice :00 run through with 404 (on the card of 404). The other bus leaves Modřice, Olympia at :17 every hour (12:17 to 18:17) to Ořechov, and on to Radostice at 12:17 to 15:17 and 18:17; it comes back past Ořechov at :41 (13:41 and 16:41 from Ořechov, 14:41 and 15:41 from Radostice 14:30 and 15:30). So the line is every hour between Modřice and Ořechov; Silůvky, Prštice and Radostice are on 404 + 510 every hour. Off the pattern: Ořechov 12:11 and 14:21 (to Modřice, železniční stanice), Modřice 12:47 and 17:47 to Ořechov; the 12:41, 17:41 and 18:41 from Ořechov in the game have no real trip (the 12:11 before; later those buses come back from Radostice as 404 + 510).',
 sim('510', 60, 'Modřice, Olympia – Ořechov, Jeřábkova, 30 minutes, at :17 (the 13:17, 14:17, 15:17 and 18:17 go on to Radostice); back from Ořechov at :41, 29 minutes (the 14:41 and 15:41 come from Radostice). Typed for 13:00-17:00. Two buses (the real :17 bus waits at Radostice or Ořechov for its :41 back).',
     leg(OLY, ORE, '15:17'), leg(ORE, OLY, '15:41'), window=['13:00', '17:00']))

CUR = '405'
line(CUR, [BOH, VES, 'Rosice, Kamínky', ZAS],
 'Bohunice – Troubsko – Omice – Rosice – Tetčice – Zastávka, every 30 minutes from Bohunice (:12 and :42, 13:42 to 19:42) and from Zastávka (:17 and :47) from 14:47 to 16:47; before and after, Zastávka has only the :47 (12:47 to 19:47). In the game the line runs every 30 both ways all day, so the :17 from Zastávka at 13:17, 14:17, 17:17, 18:17 and 19:17 have no real trip, and the :12 from Bohunice at 13:12 none (the extra buses out of Brno end at Zastávka or go on as other lines there). The records show one bus (1BY7160) on 405 course 5 and 430 course 3 on the same days (16, 17, 18 Dec); joined the two lines need 6 buses, apart 3 + 3, a tie, so they stay apart.',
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
 'Hourly Bohunice – Ostrovačice – Říčany – Domašov – Velká Bíteš: Bohunice :42 (12:42 to 19:42; the 13:42 skips Lesní Hluboké), Velká Bíteš :34 (11:34 to 17:34 and 19:34). Approximate: the 18:34 from Velká Bíteš has no real trip (the bus waits for the 19:34). Off the pattern: the 14:12 from Bohunice to Velká Bíteš (an extra bus; it ends there). From 15:12 to 18:12 a second bus an hour goes from Bohunice to Domašov (:12), and buses from Javůrek run as 401 to Bohunice (:15, 13:15 to 16:15): those trips are on the card of 423.',
 sim('401', 60, 'Bohunice – Velká Bíteš, náměstí, 39 minutes each way, Bohunice :42, Velká Bíteš :34. Typed for 12:30-20:00; the 18:34 from Velká Bíteš has no real trip. Two buses.',
     leg(BOH, VB, '15:42', notvia=['Javůrek']), leg(VB, BOH, '16:34', notvia=['Javůrek']), window=['12:30', '20:00']))

CUR = '423'; DOM, JAV, MOH, KAM, TET = 'Domašov', 'Javůrek', 'Mohelno', 'Rosice, Kamínky', 'Tetčice, železniční stanice'
line(CUR, [JAV, DOM, KAM, IVA, 'Oslavany, autobusová stanice', MOH],
 'Javůrek – Domašov – Litostrov – Rosice – Tetčice – Ivančice – Oslavany – Mohelno, with short trips Domašov – Tetčice, Tetčice – Rosice, Kamínky and Domašov – Javůrek – Litostrov. Towards Mohelno from Rosice, Kamínky 13:05, 14:05, 15:05, and from Domašov 15:39 and 16:39 (the 401 buses from Bohunice 15:12 and 16:12, passengers stay on); towards Javůrek from Mohelno 12:39, 13:39, 14:39, 15:39, 17:39. No minute repeats, so the line is typed as its six buses run in the afternoon (IDS JMK vehicle working of 28 Sep 2026, the same trips on 15 Dec): the buses from Mohelno leave Javůrek as 401 for Bohunice (:15) and come back as 401 to Domašov and on as 423. Off the pattern: Kamínky 12:07 to Mohelno, Domašov 13:14 to Tetčice, Tetčice 19:12, 18:15 to Ivančice, Oslavany 17:20 to Rosice, the Nová Ves short trips (14:07, 14:22), 401 13:15 Javůrek – Bohunice and 401 18:12 Bohunice – Domašov; all on the stops of this line and 401.',
 sim('423 + 401', 480, 'Two buses: Mohelno 12:39 and 13:39 to Javůrek, on as 401 to Bohunice 14:15 and 15:15, back as 401 to Domašov 15:12 and 16:12 and on as 423 (passengers stay on; IDS JMK vehicle blocks) through Rosice, Kamínky (16:05, 17:05) and Ivančice to Mohelno, where they wait for the next 12:39 and 13:39.',
     leg8('401', BOH, DOM, ['15:12', '16:12'], notvia=['Přibyslavice']), leg(DOM, MOH, ['15:39', '16:39']), leg(MOH, JAV, ['12:39', '13:39']), leg8('401', JAV, BOH, ['14:15', '15:15'], starts=True), window=['12:30', '18:30']),
 sim('423 Mohelno', 480, 'One bus: Rosice, Kamínky 13:05 to Mohelno, back 14:39 to Javůrek, on as 401 16:15 to Bohunice and 17:12 to Domašov, then 423 17:39 to Tetčice and 18:12 to Rosice, Kamínky.',
     one(KAM, MOH, '13:05'), one(MOH, JAV, '14:39'), one(JAV, BOH, '16:15', L='401'), one(BOH, DOM, '17:12', L='401'), one(DOM, TET, '17:39'), one(TET, KAM, '18:12', lay=0), window=['13:00', '18:30']),
 sim('423 Javůrek', 480, 'One bus: Rosice, Kamínky 14:05 to Mohelno, back 15:39 to Javůrek, 17:35 to Domašov, 18:06 back to Javůrek, 18:35 on through Rosice, Kamínky (19:05), where its run here ends.',
     one(KAM, MOH, '14:05'), one(MOH, JAV, '15:39'), one(JAV, DOM, '17:35'), one(DOM, JAV, '18:06'), one(JAV, KAM, '18:35'), window=['14:00', '19:30']),
 sim('423 Tetčice', 480, 'One bus: Tetčice 14:12 to Rosice, Kamínky, 15:05 to Mohelno, back 17:39 to Javůrek and 19:11 through Rosice to Tetčice.',
     one(TET, KAM, '14:12'), one(KAM, MOH, '15:05'), one(MOH, JAV, '17:39'), one(JAV, TET, '19:11'), window=['14:00', '20:00']),
 sim('401 + 423 Litostrov', 480, 'One bus: Ostrovačice 13:55 – Říčany – Domašov as 401, on at 14:14 as 423 to Litostrov (passengers stay on; IDS JMK vehicle block), back 14:30 to Domašov, 15:14 to Tetčice, 16:12 to Rosice, Kamínky, 16:35 back to Tetčice, 17:12 to Rosice, Kamínky, then empty to Ostrovačice (about 15 minutes, estimated).',
     leg8('401', 'Ostrovačice, náměstí', DOM, '13:55', starts=True), one(DOM, 'Litostrov', '14:14'), one('Litostrov', DOM, '14:30'), one(DOM, TET, '15:14'), one(TET, KAM, '16:12'), one(KAM, TET, '16:35'), one(TET, KAM, '17:12'),
     empty(KAM, 'Ostrovačice, náměstí Viléma Mrštíka', 15, 'empty to Ostrovačice, no stops, about 15 minutes (estimated)'), window=['13:30', '17:30']), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Ústřední hřbitov, Zastávka, Ivančice
CUR = '501'; UH, NEB = 'Brno, Ústřední hřbitov', 'Nebovidy, dolní konec'
line(CUR, [UH, 'Brno, Ořechovská', NEB, ORE],
 'Ústřední hřbitov – Moravany – Nebovidy – Ořechov. Hourly to Ořechov (Ústřední hřbitov :37 13:37 to 16:37, then 17:42 and 18:42; Ořechov :17 13:17 to 16:17 and 19:17, with 17:27 and 18:07 in between) and hourly to Nebovidy (Ústřední hřbitov :52 12:52 to 16:52, then 18:02 and 19:02; Nebovidy :04 13:04 to 17:04). Approximate (named): Ústřední hřbitov 17:37 and 18:37 stand for the 17:42 and 18:42 (5 minutes), Ořechov 17:17 and 18:17 for the 17:27 and 18:07 (10 minutes); Ústřední hřbitov 17:52 and 18:52 to Nebovidy for the 18:02 and 19:02 (10 minutes); the 18:04 from Nebovidy has no real trip. In the afternoon extra buses run to Nebovidy and back (Ústřední hřbitov 14:17, 15:07, 16:07, 17:07; Nebovidy 14:44, 15:54, 16:44, 17:24), and Ořechov 15:42 to Nebovidy: off the pattern, on the stops of this line. Off also Ústřední hřbitov 12:12 and Ořechov 12:22.',
 sim('501', 60, 'Ústřední hřbitov – Ořechov, Jeřábkova, 20 minutes, at :37; back 28 minutes at :17. Typed for 13:00-17:00; after it the real trips are 5 to 10 minutes off (named). Two buses.',
     leg(UH, ORE, '15:37'), leg(ORE, UH, '15:17'), window=['13:00', '17:00']),
 sim('501 Nebovidy', 60, 'Ústřední hřbitov – Nebovidy, dolní konec, 10 minutes, at :52; back 16 minutes at :04. Typed for 13:00-17:30. One bus.',
     leg(UH, NEB, '15:52', notvia=[ORE]), leg(NEB, UH, '16:04', notvia=[ORE]), window=['13:00', '17:30']), anchor='15:30')

CUR = '502'; OST = 'Ostopovice, smyčka'
line(CUR, [UH, OST, BOH],
 'Ústřední hřbitov – Moravany – Ostopovice – Bohunice, hourly: Ústřední hřbitov :22 (13:22 to 18:22), Bohunice :03 (13:03 to 17:03; the 18:03 slot stands for the 18:13, 10 minutes late). Between Bohunice and Ostopovice a second bus an hour, 14:23 to 17:23 out and 14:56 to 17:56 back (the 16:56 slot stands for the 16:51). Off the pattern: Ústřední hřbitov 11:42, Bohunice 12:23, and the evening Bohunice 19:13 / Ostopovice 19:26.',
 sim('502', 60, 'Ústřední hřbitov – Ostopovice – Bohunice, 23 minutes, at :22; back 27 minutes, through Kosmonautů, at :03. Typed for 13:00-19:00. Two buses.',
     leg(UH, BOH, '15:22'), leg(BOH, UH, '15:03'), window=['13:00', '19:00']),
 sim('502 Ostopovice', 60, 'Bohunice – Ostopovice, smyčka, 10 minutes, at :23; back 9 minutes, by Valašská, at :56. It runs 14:23 to 17:56; the repeats outside have no real trip. One bus.',
     leg(BOH, OST, '15:23', notvia=[UH]), leg(OST, BOH, '15:56', notvia=[UH]), window=['14:00', '18:00']))

CUR = '421'; LUK = 'Lukovany, točna'
line(CUR, [ZAS, 'Zbýšov, městský úřad', LUK],
 'Zastávka – Babice – Zbýšov – Zakřany – Lukovany, hourly: Lukovany :15, Zastávka :19 until 15:19 and :49 from 15:49. Out of Zastávka the bus goes round by Zbýšov, městský úřad. Typed as one bus runs: Lukovany 13:15, 15:15, 16:15, 18:15; Zastávka 14:19, 15:49, 16:49, 19:19. Off the pattern (a second bus): Zastávka 13:19, 14:49, 15:19, 17:49 and Lukovany 14:15, 14:45, 16:45.',
 sim('421', 480, 'Zastávka – Lukovany, 23 minutes through Zbýšov, městský úřad, at 14:19, 15:49, 16:49 and 19:19; back 22 minutes at 13:15, 15:15, 16:15 and 18:15. One bus.',
     leg(ZAS, LUK, ['14:19', '15:49', '16:49', '19:19'], stops_via=['Zbýšov, městský úřad']), leg(LUK, ZAS, ['13:15', '15:15', '16:15', '18:15']), window=['13:00', '19:30']), anchor='15:30')

CUR = '422'; HL = 'Hlína'
line(CUR, [ZAS, 'Neslovice', HL], 'Hourly Zastávka – Babice – Neslovice – Hlína: Zastávka :19 (12:19 to 16:19, 18:19), Hlína :47 (12:47 to 15:47). After 16:00 it thins: Zastávka 18:19, Hlína 17:09 and 19:09. In the game the line stays hourly: the 17:19 from Zastávka and the 16:47 and 17:47 from Hlína have no real trip, and the 18:47 stands for the 19:09 (22 minutes); the 17:09 from Hlína is off the pattern.',
 sim('422', 60, 'Zastávka – Hlína, 25 minutes, at :19; back 20 minutes at :47. Typed for 12:00-16:30. One bus.',
     leg(ZAS, HL, '14:19'), leg(HL, ZAS, '14:47'), window=['12:00', '16:30']), anchor='14:30')

CUR = '420'; STA, ZZ, VBP = 'Stanoviště', 'Zálesná Zhoř', 'Velká Bíteš, PBS'
line(CUR, [ZAS, 'Zbraslav', STA, ZZ, VBP],
 'Zastávka – Příbram na Moravě – Zbraslav – Újezd u Rosic – Stanoviště – Zálesná Zhoř – Velká Bíteš. Every hour at :19 from Zastávka, to a different end each time; two buses. One runs Zastávka 12:49 and 15:19 to Velká Bíteš (back 14:16 and 16:23), then 17:19 to Zálesná Zhoř (back 18:05): a sequence of one bus, typed as it runs. The other runs 14:19, 16:19 and 18:19 to Stanoviště (back 17:12 and 19:04); its short trips to Zbraslav, Březina (13:31, back 13:43) and Zbraslav (15:19, back 15:51) and the 14:19 to the Stanoviště road junction (back 14:59) are off the pattern, on the stops of this line.',
 sim('420 Velká Bíteš', 480, 'Zastávka – Velká Bíteš, PBS by Příbram, Zbraslav, Stanoviště and Zálesná Zhoř at 12:49 and 15:19, back 14:16 and 16:23 without the Zálesná Zhoř village; then Zastávka 17:19 – Zálesná Zhoř and back 18:05. One bus, all six trips as they run.',
     leg(ZAS, VBP, '12:49', sp=9), leg(VBP, ZAS, '14:16', sp=14), leg(ZAS, VBP, '15:19', sp=15), leg(VBP, ZAS, '16:23', sp=20), leg(ZAS, ZZ, '17:19', sp=21), leg(ZZ, ZAS, '18:05', sp=24), window=['12:30', '18:30']),
 sim('420 Stanoviště', 480, 'Zastávka – Zbraslav – Hluboké – Stanoviště, 37 minutes, at 16:19 and 18:19 (the 14:19 turns at the Stanoviště road junction a minute later, off the pattern); back from Stanoviště 17:12 and 19:04 (the 19:04 round by Příbram na Moravě, Jednota and Brodek). One bus.',
     leg(ZAS, STA, ['16:19', '18:19'], notvia=[ZZ, VBP], stops_via=['Hluboké']), leg(STA, ZAS, ['17:12', '19:04'], notvia=[ZZ, VBP]), window=['16:00', '19:30']), anchor='17:00')

CUR = '430'
line(CUR, [ZAS, 'Rapotice, železniční stanice', 'Oslavany, autobusová stanice', IVA],
 'Hourly Zastávka – Rapotice – Sudice – Ketkovice – Oslavany – Ivančice: Zastávka :19 (12:19 to 17:19 and 19:19; the 16:19 and 19:19 end at Oslavany), Ivančice :49 (15:49, 16:49, 18:49) and before that :41 (12:41, 13:41, 14:41, by Sudice; the 13:41 also by Lesní Jakubov). Approximate (named): the 13:49 and 14:49 from Ivančice stand for the 13:41 and 14:41 (8 minutes; the stop list back is that of the :49 buses, without Sudice); the 17:49 from Ivančice and the 18:19 from Zastávka have no real trip. One bus (1BY7160) also runs 405 the same day: a tie (6 joined, 3 + 3 apart), so apart; on the card of 405.',
 sim('430', 60, 'Zastávka – Ivančice, 54 minutes, at :19; back 48 minutes at :49 without Sudice. Typed for 13:00-17:30. Three buses.',
     leg(ZAS, IVA, '15:19', core_to='Oslavany, autobusová stanice'), leg(IVA, ZAS, '15:49'), window=['13:00', '17:30']), anchor='16:00')

CUR = '431'; HRU = 'Ivančice, Hrubšice'
line(CUR, [IVA, HRU], 'Hourly town line Ivančice, náměstí – Alexovice – Řeznovice – Hrubšice: náměstí :45 (11:45 to 17:45, 19:45), Hrubšice :00 (12:00 to 18:00, 20:00). Approximate (named): the 13:00 from Hrubšice stands for the 13:10; the 18:45 from náměstí and the 19:00 from Hrubšice have no real trip.',
 sim('431', 60, 'Ivančice, náměstí – Hrubšice, 12 minutes, at :45; back 15 minutes at :00. Typed for 11:30-18:30. One bus.',
     leg(IVA, HRU, '15:45'), leg(HRU, IVA, '16:00'), window=['11:30', '18:30']))

CUR = '411'; SV, DEB = 'Svatoslav, obecní úřad', 'Deblín, Pod cihelnou'
line(CUR, [SV, 'Deblín, obecní úřad', DEB, 'Přibyslavice', 'Velká Bíteš, náměstí'],
 'Two buses, typed as they run (IDS JMK vehicle working of 28 Sep 2026, the same trips on 15 Dec). One runs Velká Bíteš – Přibyslavice – Svatoslav (12:50 from Velká Bíteš, škola, back 13:15; 14:11 from Velká Bíteš, PBS) and then the Svatoslav – Deblín shuttle (once round by Křoví, 14:40) until the 17:01 from Deblín to Velká Bíteš. The other shuttles Svatoslav – Deblín at midday (12:43 to 13:51) and runs the evening round Deblín, obecní úřad 17:52 – Velká Bíteš 18:22 – Deblín 19:01 – Svatoslav. Every afternoon trip is typed.',
 sim('411', 480, 'One bus: Svatoslav 12:43 to Deblín, back 13:01, 13:13 to Deblín, back 13:51; then to Deblín, obecní úřad without passengers (assumed link: the 28 Sep working ends the bus at Svatoslav 14:00 and starts the 17:52 with no bus before it), 17:52 through Svatoslav and Přibyslavice to Velká Bíteš, náměstí, 18:22 back through Svatoslav to Deblín, 19:01 to Svatoslav.',
     leg(SV, DEB, '12:43', notvia=['Přibyslavice', 'Křoví, II', VB]), leg(DEB, SV, '13:01', notvia=['Přibyslavice', VB]), leg(SV, DEB, '13:13', notvia=['Přibyslavice', 'Křoví, II', VB]),
     leg(DEB, SV, '13:51', notvia=['Přibyslavice', VB]), empty(SV, 'Deblín, obecní úřad', 8, 'empty to Deblín, obecní úřad, no stops, 8 minutes as the trips (assumed link)'),
     one('Deblín, obecní úřad', VB, '17:52'), one(VB, DEB, '18:22'), one(DEB, SV, '19:01'), window=['12:30', '19:30']),
 sim('411 Velká Bíteš', 480, 'As the 28 Sep working runs it: Velká Bíteš, náměstí 12:52 (from škola 12:50) through Přibyslavice to Svatoslav, 13:15 back to Velká Bíteš, náměstí (on to PBS), 14:17 (from PBS 14:11) to Svatoslav, 14:40 to Křoví, II and on round to Deblín (14:49, one IDS JMK vehicle block, 0 minutes), then Deblín 15:21, Svatoslav 15:43, Deblín 16:01, Svatoslav 16:43, and the 17:01 from Deblín by Svatoslav, Pánov and Křoví to Velká Bíteš, náměstí. The bus reaches Deblín at 15:01, too late to leave again at 15:01: the 15:01 and the 15:13 back from Svatoslav are a second bus (411 Deblín).',
     one(VB, SV, '12:52'), one(SV, VB, '13:15'), one(VB, SV, '14:17'), one(SV, 'Křoví, II', '14:40'), one('Křoví, II', DEB, '14:49', lay=0),
     one(DEB, SV, '15:21'), one(SV, DEB, '15:43'), one(DEB, SV, '16:01'), one(SV, DEB, '16:43'), one(DEB, VB, '17:01'), window=['12:30', '17:30']),
 sim('411 Deblín', 480, 'Deblín 15:01 to Svatoslav, back 15:13: the bus of the 14:49 from Křoví reaches Deblín at 15:01 and turns in no less than 2 minutes.',
     one(DEB, SV, '15:01'), one(SV, DEB, '15:13'), window=['14:30', '15:30']))

CUR = '163'; TIS = 'Tišnov, železniční stanice'
line(CUR, [TIS, 'Dolní Loučky, škola', 'Níhov', VB],
 'Tišnov – Předklášteří – Dolní Loučky – Kuřimské Jestřabí – Níhov – Křižínkov – Velká Bíteš: Tišnov :08 (13:08 to 16:08, 18:08; the 17:08 ends at Křižínkov), Velká Bíteš 12:53, 14:25, 15:30, 16:30. Typed at the real minutes. Out by Lubné (the 13:08 straight, 55 minutes). Off the pattern: Tišnov 17:08 to Křižínkov and 18:08 (the bus ends at Velká Bíteš), Velká Bíteš 18:25 to Níhov. The hourly service needs three buses on the road at once (15:08 to 16:21).',
 sim('163', 480, 'Tišnov – Velká Bíteš, náměstí, 72 minutes by Lubné, at 13:08, 14:08, 15:08 and 16:08 (the 13:08 without Lubné, round by Velká Bíteš, PBS); back 51 minutes without Lubné at 12:53, 14:25, 15:30 and 16:30 (the 12:53 by Lubné, the 14:25 from PBS round). Three buses.',
     leg(TIS, VB, ['13:08', '14:08', '15:08', '16:08'], stops_via=['Lubné']), leg(VB, TIS, ['12:53', '14:25', '15:30', '16:30']), window=['12:30', '17:00']), anchor='15:30')

CUR = '153'; VVB = 'Veverská Bítýška, náměstí'
line(CUR, [IVA, 'Oslavany, Padochov, závod', ZAS, 'Říčany', VVB, TIS],
 'Ivančice – Oslavany – Zbýšov – Zastávka – Rosice – Říčany – Veverské Knínice – Veverská Bítýška – Chudčice – Sentice – Hradčany – Tišnov. Out of Ivančice every hour to Tišnov (12:00 to 16:00, round by Veverské Knínice; the 13:00 straight); back from Tišnov 13:16 and 15:16 straight, 14:06 round by Veverské Knínice, 16:06 to Zastávka only. More buses go to Tišnov than come back, so the line is typed at the real minutes as the buses run (IDS JMK vehicle working of 28 Sep 2026): the 12:00, 13:00 and 16:00 come back at 14:06, 15:16 and 13:16 (two road each way: the stop lists are those of the majority, round by Veverské Knínice out and straight back); the 14:00 comes back 16:06 to Zastávka and 18:19 to Ivančice. Off the pattern: the 15:00 from Ivančice (the bus ends at Tišnov), short trips Ivančice – Zastávka (17:00), Zastávka – Říčany (13:07), Zastávka – Ivančice (13:19, 17:19), Ivančice – Říčany and Tišnov – Veverská Bítýška (17:51), all on the stops of this line. The Tišnov – Čebín trips (12:46, 13:46) run on at Čebín as 321 to Skalička; those 321 trips are slots of the 321 + 320 circuit, so the Tišnov – Čebín trips are a line of their own, 153 Čebín (in the game the bus runs back to Tišnov empty).',
 sim('153', 480, 'Ivančice – Tišnov, 111 minutes round by Veverské Knínice, at 12:00, 13:00 (straight, 96 minutes) and 16:00; back 98 minutes straight at 13:16 and 15:16, and 14:06 round by Veverské Knínice. Three buses.',
     leg(IVA, TIS, ['12:00', '13:00', '16:00'], stops_via=['Veverské Knínice, horní konec']), leg(TIS, IVA, ['13:16', '14:06', '15:16'], sp=17), window=['12:00', '17:00']),
 sim('153 Zastávka', 480, 'One bus: Ivančice 14:00 to Tišnov round by Veverské Knínice, back 16:06 through Veverská Bítýška and Říčany to Zastávka, 18:19 to Ivančice.',
     one(IVA, TIS, '14:00'), one(TIS, ZAS, '16:06'), one(ZAS, IVA, '18:19'), window=['14:00', '19:00']),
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
CUR = '105'; ZVO, MIK, POH = 'Brno, ÚAN Zvonařka', 'Mikulov, železniční stanice', 'Pohořelice, náměstí'
line(CUR, [ZVO, UH, POH, 'Pasohlávky, rozcestí Ivaň', MIK],
 'Brno, ÚAN Zvonařka – Modřice – Pohořelice – Pasohlávky – Dolní Dunajovice – Mikulov, hourly in the late afternoon: Zvonařka :35 (14:35 to 18:35), Mikulov :10 (16:10 to 18:10). Until 15:35 a second bus an hour runs out of Brno (13:15, 14:05, 15:05) and until 14:45 into Brno (12:40, 13:40, 14:15, 14:45, 15:25). Typed at the real minutes as three buses run them: Zvonařka 13:15, 14:05, 15:05, 16:35, 17:35, 18:35; Mikulov 13:40, 14:45, 15:25, 17:10, 18:10, 20:35. Off the pattern: Zvonařka 14:35 and 15:35, Mikulov 12:40, 14:15 and 16:10, on the stops of this line. Some buses call at Pasohlávky, Aqualand Moravia; the short trips to the Pohořelice industrial zone (and the 14:37 from there to Zvonařka) are off the pattern. The 20:35 from Mikulov repeats in the game at 12:35, which stands for the real 12:40 (5 minutes; named).',
 sim('105', 480, 'Zvonařka – Mikulov, železniční stanice, 74 minutes, at 13:15, 14:05, 15:05, 16:35, 17:35 and 18:35; back 75 to 80 minutes at 13:40, 14:45, 15:25, 17:10, 18:10 and 20:35 (the 18:10 and 20:35 call at Pasohlávky, Aqualand Moravia). Three buses.',
     leg(ZVO, MIK, ['13:15', '14:05', '15:05', '16:35', '17:35', '18:35']), leg(MIK, ZVO, ['13:40', '14:45', '15:25', '17:10', '18:10', '20:35']), window=['13:00', '21:00']), anchor='16:00')

CUR = '504'
line(CUR, [UH, 'Rajhrad, železniční stanice', 'Syrovice', 'Ledce, obecní úřad', POH],
 'Ústřední hřbitov – Modřice – Rajhrad – Syrovice – Ledce – Medlov – Pohořelice, hourly: Ústřední hřbitov :10 (13:10 to 18:10), Pohořelice :00 (15:00 to 18:00, 20:00). The bus turns at Pohořelice in the same minute, as in the timetable. Approximate (named): the 14:00 from Pohořelice stands for the 14:12, the 19:10 from Ústřední hřbitov for the 19:00 (10 minutes); the 19:00 from Pohořelice and the 12:10 from Ústřední hřbitov have no real trip. Off the pattern: the 15:40 to Pohořelice, the 14:40 to Ledce (back 15:11), Pohořelice 12:30. A diversion timetable valid to 31 March 2027.',
 sim('504', 60, 'Ústřední hřbitov – Pohořelice, náměstí, 50 minutes, at :10; back 52 minutes at :00. Typed for 14:30-18:30. Two buses.', leg(UH, POH, '15:10'), leg(POH, UH, '16:00', lay=0), window=['14:30', '18:30']))

CUR = '505'; MSM = 'Modřice, smyčka'
line(CUR, [MSM, 'Rajhrad, železniční stanice', ZID],
 'Modřice, smyčka – Rajhrad – Holasice – Vojkovice – Židlochovice, every 30 minutes: Modřice :03 and :33 (14:03 to 18:33), Židlochovice :00 and :30 (14:00 to 18:00). The line starts at 13:15 / 13:18: Modřice 13:18 and Židlochovice 13:15 and 13:45 are off the pattern (the 13:33 from Modřice has no real trip), and the 18:30 from Židlochovice has none either. Short trips Židlochovice – Rajhrad at midday and in the evening (18:45) are off the pattern. The 19:14 from Rajhrad runs on at Židlochovice as 520 (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec); the 520 trip is a slot of that hourly line, so they stay apart: the 19:14 is a line of its own, 505 19:14 (in the game the bus runs back to Rajhrad empty).',
 sim('505', 30, 'Modřice, smyčka – Židlochovice, železniční stanice, 21 minutes each way, Modřice :03 and :33, Židlochovice :00 and :30. Typed for 14:00-18:30. Two buses.', leg(MSM, ZID, '15:03'), leg(ZID, MSM, '15:00'), window=['14:00', '18:30']),
 sim('505 19:14', 480, 'Rajhrad 19:14 to Židlochovice, autobusová stanice, 10 minutes; the real bus runs on as 520 (card 520), in the game everyone gets off and the bus runs back to Rajhrad empty. One bus.',
     one('Rajhrad, železniční stanice', 'Židlochovice, autobusová stanice', '19:14'), empty('Židlochovice, autobusová stanice', 'Rajhrad, železniční stanice', 10, 'empty to Rajhrad, no stops, 10 minutes as the trip'), window=['19:00', '19:40']))

CUR = '509'; CHN, CHS, MEN, CTP, RJV = 'Brno, Chrlické náměstí', 'Brno, Chrlice, smyčka', 'Měnín, obchodní středisko', 'Modřice, CTP DHL', 'Rajhradice, váha'
line(CUR, [CHN, CHS, RJV, MEN, CTP],
 'Brno, Chrlické náměstí – Chrlice – Rebešovice – Rajhradice – Otmarov – Měnín, every 30 minutes: Chrlické náměstí :21 and :51 (14:21 to 19:21), Měnín :22 and :52 (14:52 to 18:52). Before 14:21 the line is hourly (Chrlické náměstí 12:21, 13:21; Měnín 12:52, 13:52): the 12:51 and 13:51 from Chrlické náměstí (the 13:51 runs only to Rajhradice) and the 12:22, 13:22 and 14:22 from Měnín have no real trip (the 14:32 from Rajhradice is off the pattern), and the 19:22 and 19:51 have no real trip. A second line serves the Modřice industrial zone (CTP DHL, Inventec): CTP :10 and :40 through Chrlice to Rajhradice (13:40 to 15:40; from 16:10 hourly :10 to Chrlice only), back from Rajhradice :15 and :45 or from Chrlice, past Chrlice at :21 and :51 (12:51 to 17:21; none at 15:51). Chrlické náměstí – Rajhradice short trips are off the pattern.',
 sim('509', 30, 'Chrlické náměstí – Měnín, 19 minutes, at :21 and :51; back 18 minutes at :22 and :52. Typed for 14:30-19:00. Two buses.', leg(CHN, MEN, '15:21'), leg(MEN, CHN, '15:22'), window=['14:30', '19:00']),
 sim('509 Modřice', 30, 'Modřice, CTP DHL – Modřice, železniční stanice – Chrlice – Rebešovice – Rajhradice, váha, 33 minutes, at :10 and :40; back from Rajhradice at :15 and :45, 24 minutes, timed past Chrlice at :21 and :51 (the 12:51, 13:21, 13:51 and 17:21 start at Chrlice). Typed for 13:30-16:30. Approximate (named): the 15:45 from Rajhradice has no real trip; the 16:10 from CTP ends at Chrlice. Before it the 13:10 from CTP has no real trip (the first is 13:40); after it the CTP 16:40 and 17:40 and the Rajhradice 17:45 and later have no real trip, and the CTP 17:10 and 18:10 end at Chrlice. Two buses.',
     leg(CTP, RJV, '14:10', core_to=CHS), leg(RJV, CTP, knot=CHS, knot_at=['14:21']), window=['13:30', '16:30']), anchor='15:00')

CUR = '511'; BOB = 'Modřice, Bobrava, střed'
line(CUR, [MZ, BOB, 'Rajhrad, železniční stanice', 'Syrovice', 'Popovice'],
 'Modřice, železniční stanice – Bobrava shuttles at 13:05, 14:05, 16:05 and 18:05 (back :18), and two rounds Rajhrad – Syrovice – Popovice – Rajhrad (12:58, 14:15). The 15:11 Modřice, Agropodnik – smyčka is off the pattern. The 14:37 from Popovice runs on at Rajhrad as 514 to Opatovice (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec); that 514 trip is a slot of 514, so it stays on 514.',
 sim('511', 480, 'Modřice, železniční stanice – Bobrava, střed, 13 minutes, at 13:05, 14:05 and 16:05; back 9 minutes at 13:18, 14:18 and 16:18. One bus. The 18:05 is off the pattern (no trip back).', leg(MZ, BOB, ['13:05', '14:05', '16:05']), leg(BOB, MZ, ['13:18', '14:18', '16:18'], lay=0), window=['13:00', '16:30']),
 sim('511 Popovice', 480, 'The two afternoon rounds Rajhrad – Syrovice – Popovice – Rajhrad, which the timetable runs with one bus turning at Syrovice and Popovice in the same minute; with 2 minutes there they take two buses: this one Rajhrad, železniční stanice 12:58 – Syrovice, then without passengers to Popovice for 13:22 – Rajhrad, hospic, without passengers to Syrovice for 14:20 – Popovice, and without passengers to Rajhrad, železniční stanice. Popovice has no other line.',
     leg('Rajhrad, železniční stanice', 'Syrovice', '12:58'), empty('Syrovice', 'Popovice', 12, 'empty, no stops on the way (about 12 minutes by Rajhrad, estimated)'),
     leg('Popovice', 'Rajhrad, hospic', '13:22', notvia=['Rajhrad, železniční stanice']), empty('Rajhrad, hospic', 'Syrovice', 5, 'empty, no stops on the way'),
     leg('Syrovice', 'Popovice', '14:20'), empty('Popovice', 'Rajhrad, železniční stanice', 6, 'empty, no stops on the way'), window=['12:30', '15:00']),
 sim('511 Popovice B', 480, 'The second bus of the two rounds: Syrovice 13:05 – Popovice, without passengers to Rajhrad, hospic for 14:15 – Syrovice, without passengers to Popovice for 14:37 – Rajhrad, železniční stanice, then without passengers to Syrovice.',
     leg('Syrovice', 'Popovice', '13:05'), empty('Popovice', 'Rajhrad, hospic', 7, 'empty, no stops on the way'),
     leg('Rajhrad, hospic', 'Syrovice', '14:15', starts=True), empty('Syrovice', 'Popovice', 12, 'empty, no stops on the way (about 12 minutes by Rajhrad, estimated)'),
     leg('Popovice', 'Rajhrad, železniční stanice', '14:37'), empty('Rajhrad, železniční stanice', 'Syrovice', 7, 'empty, no stops on the way'), window=['12:30', '15:00']))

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
 'Židlochovice – Žabčice – Přísnotice, hourly: Židlochovice, autobusová stanice :26 (12:26 to 19:26; the 13:26 runs on to Vranovice and back, 13:51), Přísnotice :45 (14:45 to 18:45). Approximate (named): the 13:45 from Přísnotice stands for the 13:58 (13 minutes); the 19:45 has no real trip. The 19:26 is the 505 bus from Rajhrad 19:14 (through, IDS JMK block): a slot of this line, so the two stay apart; the 505 trip is a line of its own, 505 19:14 (card 505). The 14:00 / 14:15 and 12:45 short trips are off the pattern, on the stops of this line.',
 sim('520', 60, 'Židlochovice, autobusová stanice – Přísnotice, 17 minutes, at :26; back 15 minutes at :45. Typed for 13:00-19:30. One bus.', leg(ZAS_, PRI, '15:26'), leg(PRI, ZAS_, '15:45'), window=['13:00', '19:30']))

CUR = '528'; BLU = 'Blučina, náměstí'
line(CUR, [ZID, BLU],
 'Židlochovice – Blučina, every 30 minutes in the late afternoon: Židlochovice :28 and :58 (15:58 to 17:28), Blučina :17 and :47 (16:17 to 17:17; 14:17, 14:47 earlier, 17:57 later). The 13:08 runs on to Měnín (back 13:29), whose stops 151 and 509 serve.',
 sim('528', 480, 'Židlochovice, železniční stanice – Blučina, náměstí, 11 minutes, at 13:08, 13:53, 14:28, 15:58, 16:28, 16:58, 17:28 and 18:23; back 9 minutes at 13:37, 14:17, 14:47, 16:17, 16:47, 17:17, 17:57 and 18:57. One bus.',
     leg(ZID, BLU, ['13:08', '13:53', '14:28', '15:58', '16:28', '16:58', '17:28', '18:23']), leg(BLU, ZID, ['13:37', '14:17', '14:47', '16:17', '16:47', '17:17', '17:57', '18:57']), window=['13:00', '19:00']), anchor='16:30')

CUR = '530'; VRA, DRN = 'Vranovice, železniční stanice', 'Drnholec'
line(CUR, [VRA, 'Ivaň', 'Pasohlávky, rozcestí Ivaň', DRN],
 'Vranovice – Ivaň – Pasohlávky – Brod nad Dyjí – Drnholec, hourly: Vranovice :15 (14:15 to 17:15, 19:15), Drnholec :15 (13:15, 15:15 to 17:15). The 13:45 from Vranovice is the 165 bus from Hustopeče and the 14:25 from Drnholec its way back (on the card of 165). Approximate (named): the 18:15 from Vranovice runs only to Ivaň; the 18:15 from Drnholec stands for the 18:10; the 14:15 and 19:15 from Drnholec have no real trip. The 19:15 from Vranovice runs on at Drnholec as 174 to Nový Přerov (19:45): a through bus, kept apart because the 530 trip is a slot of this hourly line; the 174 part is a line of its own, 174 19:45, on the Břeclavsko · Hodonínsko sheet.',
 sim('530', 60, 'Vranovice, železniční stanice – Drnholec, 30 minutes each way, at :15 from both ends. Typed for 15:00-18:00. Two buses.', leg(VRA, DRN, '15:15'), leg(DRN, VRA, '16:15'), window=['15:00', '18:00']))

CUR = '165'; HUS = 'Hustopeče, autobusové nádraží'
line(CUR, [POH, 'Přibice, kostel', VRA, 'Starovice', HUS],
 'Pohořelice – Přibice – Vranovice – Velké Němčice – Uherčice – Starovice – Hustopeče, hourly: Pohořelice :24, Hustopeče :47 (13:24 to 18:24 and 13:47 to 18:47). The 13:24 and 14:24 go through the centre of Velké Němčice (škola, obecní úřad); the line keeps the main road, as the other trips. The centre of Velké Němčice has its own small line, 165 Velké Němčice, with the 12:45 from Vranovice to Hustopeče and the 14:27 from Hustopeče to Velké Němčice, obecní úřad, the other two afternoon calls there. Short trips Vranovice – Pohořelice and Hustopeče – Vranovice are off the pattern. The 13:17 from Hustopeče runs on at Vranovice as 530 to Drnholec (13:45; IDS JMK vehicle blocks): both trips are off their lines\' patterns, so they are typed together as "165 + 530".',
 sim('165', 60, 'Pohořelice – Hustopeče, 47 minutes by the main road past Velké Němčice, as the 15:24 to 18:24 run (the 13:24 and 14:24 go through the centre of Velké Němčice, 53 minutes); back 47 minutes. It runs 13:24 to 18:47; the repeats outside have no real trip. Three buses.', leg(POH, HUS, '15:24'), leg(HUS, POH, '15:47'), window=['13:00', '19:00']),
 sim('165 Velké Němčice', 480, 'Two real trips through the centre of Velké Němčice (škola, obecní úřad), one bus: Vranovice 12:45 through the centre to Hustopeče (32 minutes), Hustopeče 14:27 to Velké Němčice, obecní úřad (21 minutes), where the real trip ends; then back to Vranovice without passengers (11 minutes, as the 12:45 takes; assumed). In reality two buses run them (the 12:45 goes on from Hustopeče as the 13:47 to Pohořelice); here one bus takes both. One bus.',
     one(VRA, HUS, '12:45'), one(HUS, 'Velké Němčice, obecní úřad', '14:27'), empty('Velké Němčice, obecní úřad', VRA, 11, 'empty to Vranovice, no stops, 11 minutes as the 12:45 takes (assumed)'), window=['12:30', '15:00']),
 sim('165 + 530', 480, 'Hustopeče 13:17 – Vranovice as 165, on as 530 at 13:45 to Drnholec, back from Drnholec 14:25 as 530 (also off its pattern), then empty to Hustopeče (27 minutes, as the 13:17 takes). One bus.',
     leg(HUS, VRA, '13:17', notvia=[POH]), leg8('530', VRA, DRN, '13:45'), leg8('530', DRN, VRA, '14:25'), empty(VRA, HUS, 27, 'empty to Hustopeče, no stops'), window=['13:00', '15:00']))

CUR = '151'; JIR, KOB, SOK, ZAT, UJE = 'Brno, Jírova', 'Kobylnice, obecní úřad', 'Sokolnice, železniční stanice', 'Žatčany, náves', 'Újezd u Brna, škola'
line(CUR, [JIR, 'Šlapanice, Riegrova', KOB, SOK, ZAT, MEN, ZID],
 'Brno, Jírova – Podolí – Šlapanice – Kobylnice – Sokolnice – Žatčany – Měnín – Blučina – Židlochovice. Jírova :15 every hour, each to its own end: Židlochovice (12:15, 14:15), Sokolnice (13:15, 18:15), Měnín (15:15, 17:15), Kobylnice (16:15); back from Židlochovice 11:56, 13:56, 14:56 and 16:56 (and 15:31 to Měnín, back 16:12). No minute repeats to one end, so the long trips are typed as their buses run (IDS JMK vehicle working of 28 Sep 2026, the same trips on 15 Dec): 151 (14:15 – 15:31 – 16:12 – 16:56 – 18:15 to Sokolnice; its 11:56 from Židlochovice before is off the pattern), 151 Měnín (12:15 – 13:56 – 15:15 to Měnín) and 151 Měnín B (14:56 – 17:15 to Měnín), each trip to its own end. The 13:15 to Sokolnice runs on as 610 to Dambořice (13:56; IDS JMK block) and that bus comes back as 610 at 14:56: line 151 + 610 (the 151 part has more stops, so it is on this sheet). Jírova :45 to Kobylnice and back from Kobylnice :12 is the line 151 Kobylnice, every hour. The 12:45 to Kobylnice (a slot of 151 Kobylnice) runs on as line 48 Kobylnice 13:12 – Prace and back Prace 13:38 – Kobylnice, then as 151 from Kobylnice 13:42 to Jírova (IDS JMK vehicle blocks): the bus is a 151 bus, the two 48 trips are line 48 of the Brno buses sheet. This round and the 151 13:42 from Kobylnice are typed on no page. The Sokolnice – Žatčany trips that run on as 612 are the line "151 + 612". Off the pattern: Jírova 16:15 to Kobylnice and its 16:42 back, 18:42 from Kobylnice (a second Kobylnice bus at the end of the afternoon), Jírova 16:45 and 18:45 to Šlapanice and Šlapanice 17:21 to Jírova, all on the stops of this line.',
 sim('151', 480, 'One bus, as the 28 Sep working runs it (its 11:56 from Židlochovice before is left out, so that no repeat falls in the afternoon): Jírova 14:15 to Židlochovice, 15:31 to Měnín, 16:12 back to Židlochovice, 16:56 to Jírova, 18:15 to Sokolnice, where the real trip ends; then back to Jírova without passengers (35 minutes, as the 13:15 takes; assumed).',
     one(JIR, ZID, '14:15'), one(ZID, MEN, '15:31'), one(MEN, ZID, '16:12'), one(ZID, JIR, '16:56'), one(JIR, SOK, '18:15'),
     empty(SOK, JIR, 35, 'empty to Brno, Jírova, no stops, 35 minutes as the 13:15 takes (assumed)'), window=['14:00', '19:00']),
 sim('151 Měnín', 480, 'One bus: Jírova 12:15 to Židlochovice, 13:56 back to Jírova (assumed link: the 12:15 ends at Židlochovice 13:30 and the 28 Sep working names no bus for the 13:56), 15:15 to Měnín, obchodní středisko, where the real trip ends; then back to Jírova without passengers (57 minutes, as the trips take; assumed).',
     one(JIR, ZID, '12:15'), one(ZID, JIR, '13:56'), one(JIR, MEN, '15:15'), empty(MEN, JIR, 57, 'empty to Brno, Jírova, no stops, 57 minutes as the trips (assumed)'), window=['12:00', '16:30']),
 sim('151 Měnín B', 480, 'One bus, as the 28 Sep working runs it: Židlochovice 14:56 to Jírova, 17:15 to Měnín, obchodní středisko, where the real trip ends; then back to Židlochovice without passengers (18 minutes, as the 16:12 takes; assumed).',
     one(ZID, JIR, '14:56'), one(JIR, MEN, '17:15'), empty(MEN, ZID, 18, 'empty to Židlochovice, no stops, 18 minutes as the 16:12 (assumed)'), window=['14:30', '18:30']),
 sim('151 + 610', 480, 'One bus, as the 28 Sep working runs it: Jírova 13:15 to Sokolnice (13:50) as 151, on at 13:56 as 610 to Dambořice (passengers stay on; IDS JMK vehicle block), back at 14:56 as 610 to Sokolnice; then back to Jírova without passengers (35 minutes, as the 13:15 takes; assumed). The 610 trips are typed here, not on the Vyškovsko sheet. One bus.',
     one(JIR, SOK, '13:15'), one(SOK, 'Dambořice', '13:56', L='610'), one('Dambořice', SOK, '14:56', L='610'), empty(SOK, JIR, 35, 'empty to Brno, Jírova, no stops, 35 minutes as the 13:15 takes (assumed)'), window=['13:00', '16:00']),
 sim('151 Kobylnice', 60, 'Jírova – Podolí – Šlapanice – Kobylnice, 27 minutes, at :45; back 29 minutes at :12. The bus turns at Kobylnice in the same minute, as in the timetable. Typed for 13:30-16:30; outside it the 13:12 from Kobylnice (the 12:45 bus runs on to Prace as 48) and the 17:12 and 18:12 have no real trip, and the 16:45 ends at Šlapanice. One bus.',
     leg(JIR, KOB, '14:45', notvia=[SOK]), leg(KOB, JIR, '15:12', lay=0, starts=True), window=['13:30', '16:30']),
 sim('151 + 612', 480, 'Sokolnice – Újezd u Brna – Žatčany as 151 (13:04, 15:34; the 13:54 waits at Újezd u Brna, škola and leaves at 14:08), on at Žatčany as 612 back to Sokolnice (13:11, 14:11, 15:41): the same bus, passengers stay on (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec). One bus.',
     leg(SOK, ZAT, knot=UJE, knot_at=['13:08', '14:08', '15:38'], sp=75), leg8('612', ZAT, SOK, ['13:11', '14:11', '15:41'], starts=True), window=['13:00', '16:00']))

CUR = '612'; BOL = 'Boleradice'
line(CUR, [SOK, ZAT, 'Šitbořice, Nikolčická', 'Diváky, obecní úřad', BOL],
 'Sokolnice – Telnice – Žatčany – Moutnice – Těšany – Šitbořice – Diváky – Boleradice, hourly through Žatčany: Sokolnice :26 (12:26, 14:26 to 19:26), Boleradice :17 (12:17, 15:17 to 19:17). More buses run the direct road without Žatčany and Moutnice, about hourly (Sokolnice 14:00, 15:00, 15:56, 16:56, 17:56; Boleradice 13:17, 14:45, 15:50 by Moutnice, Rozařín and Měnín, Jalovisko, 16:57 straight): a second line, typed at the real minutes (no minute repeats). Off the pattern: Sokolnice 13:26 to Šitbořice only and 17:56, Boleradice 14:17 by Borkovany. In the game the 13:26 from Sokolnice and the 13:17 and 14:17 from Boleradice of the hourly line have no real trip through Žatčany (the real 13:17 runs by Jalovisko, on 612 Jalovisko). The Žatčany – Sokolnice trips at 13:11, 14:11 and 15:41 are the way back of 151 + 612. The 13:17 back runs by Jalovisko and the 14:17 by Borkovany (Borkovany is on 109, Břeclavsko · Hodonínsko sheet).',
 sim('612', 60, 'Sokolnice – Žatčany – Boleradice, 42 minutes, at :26; back 44 minutes at :17. Typed for 14:30-19:30. Two buses.', leg(SOK, BOL, '15:26', via=[ZAT]), leg(BOL, SOK, '16:17', via=[ZAT]), window=['14:30', '19:30']),
 sim('612 Jalovisko', 480, 'Sokolnice – Boleradice by the direct road, 32 minutes, at 14:00, 15:00, 15:56 and 16:56; back by Moutnice, Rozařín and Měnín, Jalovisko at 13:17, 14:45 and 15:50 (41 to 47 minutes) and straight at 16:57 (34 minutes). Jalovisko and Rozařín have no other line. Two buses.',
     leg(SOK, BOL, ['14:00', '15:00', '15:56', '16:56'], notvia=[ZAT]), leg(BOL, SOK, ['13:17', '14:45', '15:50', '16:57'], notvia=[ZAT, 'Borkovany'], stops_via=['Měnín, Jalovisko']), window=['13:00', '17:30']))

# ------------------------------------------------------------------------------------------------ north: Brno, Zoologická zahrada, Královo Pole, Kuřim, Tišnov
CUR = '302'; KZ = 'Kuřim, železniční stanice'; ULU = 'Brno, U Luhu'
line(CUR, [ZOO, ULU, 'Rozdrojovice, Obecnice', 'Jinačovice', KZ],
 'Zoologická zahrada – Bystrc – Rozdrojovice – Jinačovice – Kuřim, run by ČSAD Tišnov and DPMB together; every trip of both is here. Every 30 minutes to Kuřim: Zoologická zahrada :13 and :43 (14:13 to 16:43; 13:13 and 17:13 to Kuřim, Prefa), Kuřim :23 and :53 (14:23 to 17:23; 13:23, 18:23, 18:53). Zoologická zahrada – U Luhu every 30 minutes (:28 and :58 out, :19 and :49 back, 14:28 to 17:49), mostly DPMB buses. Outside 14:00-17:30 the every-30 line keeps its minutes only in part: approximate (named) the Zoologická zahrada 18:13, 18:43, 19:13 and 19:43 stand for the 18:17, 18:47, 19:17 and 19:47 (4 minutes); the 12:13, 12:43, 13:43 and 17:43 from Zoologická zahrada (the 13:43 and 17:43 run only to Jinačovice) and the 12:23, 12:53, 13:53, 17:53 and 19:23 from Kuřim have no real trip. Off the pattern: Zoologická zahrada – Jinačovice (13:43, 17:43; back 13:00, 14:00, 18:05), Kuřim, Prefa 18:07.',
 sim('302', 30, 'Zoologická zahrada – Kuřim, železniční stanice, 23 minutes each way, Zoologická zahrada :13 and :43, Kuřim :23 and :53. Typed for 14:00-17:30. Three buses (the bus waits 17 minutes at Kuřim and 27 at Zoologická zahrada, as in the timetable).',
     leg(ZOO, KZ, '15:13'), leg(KZ, ZOO, '15:23'), window=['14:00', '17:30']),
 sim('302 U Luhu', 30, 'Zoologická zahrada – U Luhu, 7 minutes each way, ČSAD Tišnov and DPMB trips together, at :28 and :58; back :19 and :49. It runs 14:28 to 17:49; the repeats outside have no real trip. One bus.', leg(ZOO, ULU, '15:28', notvia=['Jinačovice']), leg(ULU, ZOO, '15:19', starts=True), window=['14:20', '17:50']), anchor='15:30')

CUR = '303'; VVB = 'Veverská Bítýška, náměstí'
line(CUR, [ZOO, 'Veverská Bítýška, rozcestí Mečkov', 'Hvozdec', VVB],
 'Zoologická zahrada – Hrad Veveří – Veverská Bítýška, run by ČSAD Tišnov and DPMB together; every trip of both is here. Every 30 minutes out of Brno: :43 by Mečkov (12:43 to 18:43) and :13 by Hvozdec and the Veverská Bítýška estate (12:13, 14:13 to 19:13; the 13:13 goes by Mečkov). Back by Mečkov at :21 (13:21 to 16:21, 18:21, 19:21) and :51 (13:51 to 15:51), by Hvozdec only 12:15, 12:45 and 17:15. Two lines every hour. Approximate (named): the 17:21 back stands for the 17:15 by Hvozdec (6 minutes); in the game the 13:13 by Hvozdec (the real one goes by Mečkov) and the :51 back at 12:51, 16:51, 17:51, 18:51 and 19:51 have no real trip. Off the pattern: 13:13 and 17:43 by Mečkov, back 12:15 and 12:45 by Hvozdec.',
 sim('303', 60, 'Zoologická zahrada – Veverská Bítýška, náměstí by Mečkov, 21 minutes, at :43; back 19 minutes at :21. Typed for 13:00-19:00; the 17:21 stands for the 17:15 by Hvozdec. One bus.', leg(ZOO, VVB, '15:43', via=['Veverská Bítýška, rozcestí Mečkov']), leg(VVB, ZOO, '15:21', via=['Veverská Bítýška, rozcestí Mečkov']), window=['13:00', '19:00']),
 sim('303 Hvozdec', 60, 'Out by Hvozdec and the estate (Zoologická zahrada :13, 25 minutes), back by Mečkov (:51, 19 minutes). Hvozdec has no other line. Typed for 13:30-16:30, where both ends run on the minute. One bus.',
     leg(ZOO, VVB, '14:13', via=['Hvozdec']), leg(VVB, ZOO, '14:51', via=['Veverská Bítýška, rozcestí Mečkov']), window=['13:30', '16:30']), anchor='15:30')

CUR = '304'; NC, POD, DIL, ZAH, KTE = 'Brno, NC Královo Pole', 'Kuřim, Podlesí', 'Kuřim, Díly pod sv. Jánem', 'Kuřim, Záhoří', 'Kuřim, TE'
line(CUR, [NC, 'Česká, Hlavní', KZ, 'Kuřim, TOS', POD],
 'Královo Pole – Řečkovice – Česká – Kuřim – Podlesí, every 30 minutes, with a different road inside Kuřim almost every trip: straight, round by Kuřim, Prefa, or round by Kuřim, TE (NC Královo Pole :08 straight, :38 by Prefa until 14:38 and by TE from 15:38; back from Podlesí 13:25, 15:38, 16:38 straight, 14:03, 14:33, 15:06 by Prefa, 14:33, 16:06, 17:06, 17:36, 18:03 by TE). Typed as its four buses run (IDS JMK vehicle working of 28 Sep 2026, the same trips on 15 Dec), each trip with its own road. Off the pattern: NC 13:03, Podlesí 14:03 (to Královo Pole, nádraží), 18:55 and the later evening. Kuřim, TE has no other afternoon line here but 841314. In Kuřim a town shuttle Díly pod sv. Jánem – železniční stanice – Záhoří runs every 30 minutes (Díly :15 and :45, Záhoří :29 and :59). The trips from Královo Pole, nádraží to Záhoří (14:59, 18:34) are off the pattern.',
 sim('304', 480, 'One bus: Podlesí 12:55 to NC Královo Pole straight, 13:38 back by Prefa, 14:33 by Prefa and TE, 15:38 back by TE, 16:38 straight, 17:38 back by TE.',
     one(POD, NC, '12:55'), one(NC, POD, '13:38'), one(POD, NC, '14:33'), one(NC, POD, '15:38'), one(POD, NC, '16:38'), one(NC, POD, '17:38'), window=['12:30', '18:30']),
 sim('304 Prefa', 480, 'One bus: Podlesí 13:25 to NC Královo Pole straight, 14:08 back straight, 15:06 by Prefa, 16:08 back straight, 17:06 by TE, 18:08 back to Kuřim, TOS, then empty to Podlesí (2 minutes, estimated).',
     one(POD, NC, '13:25'), one(NC, POD, '14:08'), one(POD, NC, '15:06'), one(NC, POD, '16:08'), one(POD, NC, '17:06'), one(NC, 'Kuřim, TOS', '18:08'), empty('Kuřim, TOS', POD, 2, 'empty to Podlesí, no stops, 2 minutes (estimated)'), window=['13:00', '19:00']),
 sim('304 Královo Pole', 480, 'One bus: NC Královo Pole 14:38 to Podlesí by Prefa, 15:38 back straight, 16:38 to Podlesí by TE, 17:36 back by TE to Královo Pole, nádraží, then empty to NC Královo Pole (3 minutes, estimated).',
     one(NC, POD, '14:38'), one(POD, NC, '15:38'), one(NC, POD, '16:38'), one(POD, 'Královo Pole, nádraží', '17:36'), empty('Brno, Královo Pole, nádraží', NC, 3, 'empty to NC Královo Pole, no stops, 3 minutes (estimated)'), window=['14:30', '18:30']),
 sim('304 TE', 480, 'One bus: NC Královo Pole 15:08 to Podlesí straight, 16:06 back by TE, 17:08 to Podlesí by TE, 18:03 back by Prefa and TE, 18:58 to Podlesí straight, 19:55 back straight.',
     one(NC, POD, '15:08'), one(POD, NC, '16:06'), one(NC, POD, '17:08'), one(POD, NC, '18:03'), one(NC, POD, '18:58'), one(POD, NC, '19:55'), window=['15:00', '20:30']),
 sim('304 Kuřim', 30, 'Kuřim, Díly pod sv. Jánem – železniční stanice – Záhoří, 13 minutes, at :15 and :45; back 11 minutes through the poliklinika at :29 and :59. It runs 13:59 to 18:15; in the game the 18:29 from Záhoří (the real one ends at the railway station) and the 18:45 from Díly have no real trip; Kuřim, železniční stanice 13:53 to Záhoří is off the pattern. One bus.', leg(DIL, ZAH, '15:15', lay=1), leg(ZAH, DIL, '15:29', lay=1), window=['14:00', '18:00']), anchor='15:30')

CUR = '311'; DRA = 'Drásov, náměstí'
line(CUR, [KZ, DRA, TIS],
 'Hourly Kuřim – Čebín – Malhostovice – Drásov – Tišnov: Kuřim, železniční stanice :23 (11:23 to 20:23), Tišnov :09 (11:09 to 17:09, 19:10). Some trips start or end at Kuřim, Prefa (13:09, 14:09; back 14:13; Prefa is on 314) or Kuřim, TE (17:09, 18:13; TE is on 304). Approximate (named): the 18:09 from Tišnov has no real trip. The 14:39 from Tišnov is extra (off the pattern). The 18:55 from Drásov is the 320 bus from Malhostovice (line 320 + 311, on the card of 320).',
 sim('311', 60, 'Kuřim, železniční stanice – Tišnov, 22 minutes, at :23; back 24 minutes at :09. Typed for 12:00-20:00; the 18:09 from Tišnov has no real trip. Two buses.', leg(KZ, TIS, '15:23'), leg(TIS, KZ, '15:09'), window=['12:00', '20:00']))

CUR = '312'; LAZ = 'Lažánky'
line(CUR, [KZ, 'Moravské Knínice', VVB, LAZ, 'Braníškov', 'Deblín, obecní úřad', TIS],
 'Kuřim – Moravské Knínice – Chudčice – Veverská Bítýška – Lažánky – Maršov – Braníškov – Deblín – Úsuší – Nelepeč – Vohančice – Tišnov, hourly: Kuřim, železniční stanice :23 (12:23, 14:23 to 19:23; some start at Kuřim, TE or škola Jungmannova), Tišnov :36 (12:36 to 17:36, 18:37). The roads differ by trip (by Úsuší or not): the stop lists are those of the majority (out without Úsuší, back by Úsuší). Between Kuřim and Lažánky or Braníškov a second bus an hour: Kuřim :53 (13:53 to 17:53), back from Lažánky :36 (14:36 from Braníškov, 15:36, 16:36, 17:36). In the game the 13:23 from Kuřim, the 19:36 from Tišnov, and the 13:36 and 18:36 from Lažánky and 18:53 from Kuřim to Lažánky have no real trip. Off the pattern: Tišnov 15:06, Lažánky 13:03, Kuřim, TOS 13:16 to Braníškov, Svatoslav 14:00 to Tišnov, Kuřim 15:08 to Veverská Bítýška, all on the stops of this line and 411.',
 sim('312', 60, 'Kuřim, železniční stanice – Tišnov, 57 minutes each way, Kuřim :23, Tišnov :36. Typed for 14:00-19:00. Three buses.', leg(KZ, TIS, '15:23'), leg(TIS, KZ, '15:36'), window=['14:00', '19:00']),
 sim('312 Lažánky', 60, 'Kuřim, železniční stanice – Veverská Bítýška – Lažánky, 26 minutes, at :53; back 27 minutes at :36. Typed for 14:00-18:00. Two buses.', leg(KZ, LAZ, '16:53'), leg(LAZ, KZ, '16:36'), window=['14:00', '18:00']))

CUR = '320'; NUZ, LIP, CEB, SEN = 'Malhostovice, Nuzířov', 'Lipůvka', 'Čebín, železniční stanice', 'Sentice, obecní úřad'
line(CUR, [SEN, CEB, DRA, NUZ, LIP],
 'Sentice – Čebín – Drásov – Malhostovice – Lipůvka: from Sentice :24 past Čebín :30 every hour, in turn to Malhostovice, Nuzířov and to Lipůvka; back past Malhostovice, Nuzířov :12 to Čebín :28. The same buses run 321: on the card of 321. The 18:47 from Nuzířov runs on at Drásov as 311 to Tišnov (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec): both trips are off their lines\' patterns, so they are typed together as "320 + 311".',
 sim('320 + 311', 480, 'Malhostovice, Nuzířov 18:47 – Drásov as 320, on at 18:55 as 311 to Tišnov; then empty back to Nuzířov (about 20 minutes, estimated). One bus.',
     leg(NUZ, DRA, '18:47', starts=True), leg8('311', DRA, TIS, '18:55', starts=True), empty(TIS, NUZ, 20, 'empty to Malhostovice, Nuzířov, no stops, about 20 minutes (estimated)'), window=['18:30', '20:30']))

CUR = '321'; SKA = 'Skalička, chaloupky'
line(CUR, [CEB, 'Drásov, kostel', SKA, SEN],
 'Čebín – Drásov – Všechovice – Skalička, every hour: Čebín :00, Skalička :37 back past Čebín (:58) to Sentice (:04) (from 13:37; the 12:37 in the game has no real trip). At Sentice the bus leaves 20 minutes later as 320 (Sentice :24, Čebín :30), in turn to Lipůvka (odd hours, back :06) and to Malhostovice, Nuzířov (even hours, back :12), and comes back to Čebín at :28 for the next 321. The 13:30 and 18:30 from Čebín start there (the bus comes from Nuzířov or Lipůvka). As one circuit 3 buses; 321 and 320 apart, each with its trips as they run, would need 4. The 13:00 and 14:00 from Čebín are 153 buses from Tišnov (12:46, 13:46; IDS JMK vehicle blocks); they are slots of the every-120 circuit 321 + 320 (Čebín :00 every hour, alternately in its two halves), so the two lines stay apart and the 153 trips Tišnov – Čebín are a line of their own, 153 Čebín (card 153).',
 sim('321 + 320', 120, 'Every 120, with Čebín, Skalička and Sentice twice in the schedule, so the buses alternate as the real ones do: Čebín :00 in even hours to Skalička as 321 (21 minutes), back :37 past Čebín to Sentice (27 minutes), on as 320 past Čebín :30 (odd hours) to Lipůvka (27 minutes), back :06 (even hours) to Čebín (22 minutes); then Čebín :00 in odd hours to Skalička, back :37 to Sentice, on as 320 past Čebín :30 (even hours) to Malhostovice, Nuzířov (21 minutes), back :12 (odd hours) to Čebín (16 minutes). The 320 legs are timed at Čebín :30, where the 13:30 and 18:30 start; the 18:37 from Skalička ends at Čebín. Three buses.',
     leg(CEB, SKA, '14:00'), leg(SKA, SEN, '14:37', core_to=CEB), leg8('320', SEN, LIP, knot=CEB, knot_at=['15:30'], core_to=LIP), leg8('320', LIP, CEB, '16:06', starts=True),
     leg(CEB, SKA, '17:00'), leg(SKA, SEN, '17:37', core_to=CEB), leg8('320', SEN, NUZ, knot=CEB, knot_at=['18:30'], notvia=[LIP]), leg8('320', NUZ, CEB, '19:12', notvia=[LIP], starts=True)), anchor='16:00')

CUR = '331'; PEJ = 'Tišnov, Pejškov'
line(CUR, [TIS, 'Březina', 'Heroltice', PEJ],
 'Tišnov – Hradčany – Březina – Heroltice – Pejškov and back by Vohančice: Tišnov 12:47, 13:57 (on to Deblín), 14:57, 15:57, 16:57, 17:57; back from Pejškov 13:10 and 15:40 the same road, 17:20 and 18:20 by Vohančice, Závist; from Deblín 14:41. One bus, typed as it runs, each trip with its own road. Off the pattern: the 13:57 to Deblín and back 14:41 (a second bus) and 15:57 (the bus ends at Pejškov), on the stops of this line and 411.',
 sim('331', 480, 'One bus: Tišnov 12:47 to Pejškov, back 13:10 the same road; 14:57 to Pejškov, back 15:40; 16:57 to Pejškov, back 17:20 by Vohančice, Závist; 17:57, back 18:20.',
     one(TIS, PEJ, '12:47'), one(PEJ, TIS, '13:10'), one(TIS, PEJ, '14:57'), one(PEJ, TIS, '15:40'), one(TIS, PEJ, '16:57'), one(PEJ, TIS, '17:20', lay=2), one(TIS, PEJ, '17:57'), one(PEJ, TIS, '18:20', lay=2), window=['12:30', '18:30']), anchor='17:00')

CUR = '332'; HD, RAS, LOM, LOS = 'Hluboké Dvory', 'Rašov, hostinec', 'Lomnice, náměstí', 'Lomnice, škola'
line(CUR, [TIS, 'Železné, obec', HD, 'Bukovice, rozcestí 1.0', RAS, LOM],
 'Tišnov – Železné – Hájek – Jamné – Rohozec – Unín – Hluboké Dvory – Bukovice – Rašov – Lomnice: Tišnov every hour at :36 to a different end, two buses. Each bus is a Simutrans line with its afternoon as it runs.',
 sim('332', 480, 'Tišnov 12:36 to Lomnice, back from Lomnice, škola 13:32; Tišnov 14:36 to Rašov, back 15:55; Tišnov 16:36 to Hluboké Dvory, back 17:29; Tišnov 18:06 to Rašov, back 18:55. One bus.',
     leg(TIS, LOM, '12:36'), leg(LOS, TIS, '13:32'), leg(TIS, RAS, '14:36', notvia=[LOM]), leg(RAS, TIS, '15:55', starts=True), leg(TIS, HD, '16:36', notvia=[RAS, 'Bukovice, rozcestí 1.0']),
     leg(HD, TIS, '17:29', starts=True), leg(TIS, RAS, '18:06', notvia=[LOM]), leg(RAS, TIS, '18:55', starts=True), window=['12:30', '19:30']),
 sim('332 Bukovice', 480, 'Tišnov 13:36 to Hluboké Dvory, back 14:29; Tišnov 15:36 to Bukovice, rozcestí, then 16:14 to Hluboké Dvory, where the bus ends its day; it goes back to Tišnov empty. One bus.',
     leg(TIS, HD, '13:36', notvia=[RAS, 'Bukovice, rozcestí 1.0']), leg(HD, TIS, '14:29', starts=True), leg(TIS, 'Bukovice, rozcestí 1.0', '15:36'), leg('Bukovice, rozcestí 1.0', HD, '16:14'),
     empty(HD, TIS, 22, 'empty to Tišnov, no stops'), window=['13:30', '16:30']))

CUR = '333'; OSI = 'Osiky, točna'
line(CUR, [TIS, 'Šerkovice', LOM, OSI],
 'Tišnov – Lomnička – Šerkovice – Lomnice – Brumov – Osiky. To Osiky: Tišnov 13:07, 14:07, 15:07, 16:07 (18:39), back from Osiky 14:15, 15:11, 16:05, 17:35. To Lomnice only: Tišnov 13:37, 14:37, 15:37, 17:07, back from Lomnice 14:05, 15:05, 16:00, 17:30 (by Lomnička, u Hamru). The Lomnice trips 12:19, 12:37, 17:00, 18:07 and 19:00 are run by the 340 bus (through buses at Lomnice, náměstí): on the card of 340. The minutes do not repeat, so both are typed as they run. Off the pattern: Tišnov 12:07 to Lomnice and its bus back from Lomnice 13:30 (it waits there an hour; 28 Sep working), Tišnov 18:39 to Osiky, all on the stops of this line.',
 sim('333', 480, 'Tišnov – Lomnice – Osiky, točna, 48 minutes, four trips out; back 46 minutes, four trips (the 15:11 by its own road, without Osiky village and Brumov). Two buses.', leg(TIS, OSI, ['13:07', '14:07', '15:07', '16:07']), leg(OSI, TIS, ['14:15', '15:11', '16:05', '17:35']), window=['13:00', '18:30']),
 sim('333 Lomnice', 480, 'Tišnov – Lomnice, náměstí, 22 minutes, at 13:37, 14:37, 15:37 and 17:07; back 14:05, 15:05, 16:00 and 17:30, 17 to 21 minutes, by Lomnička, u Hamru (the 16:00 by Šerkovice and Lomnička, obecní úřad). One bus.', leg(TIS, LOM, ['13:37', '14:37', '15:37', '17:07'], notvia=[OSI]), leg(LOM, TIS, ['14:05', '15:05', '16:00', '17:30'], notvia=[OSI], stops_via=['Lomnička, u Hamru']), window=['13:00', '18:00']))

CUR = '335'; DRO, DRH = 'Dolní Rožínka, autobusová stanice', 'Drahonín'
line(CUR, [TIS, 'Kaly', DRH, DRO],
 'Tišnov – Předklášteří – Kaly – Olší – Drahonín – Dolní Rožínka: Tišnov :36 every hour, in turn to Dolní Rožínka (14:36, 16:36, 18:36) and to Drahonín (15:36, 17:36); back from Dolní Rožínka 12:35, 13:35, 14:35, 16:28 and 18:35, from Drahonín 16:04. Typed as its two buses run (IDS JMK vehicle working of 28 Sep 2026), each trip with its own road. Off the pattern: Dolní Rožínka 12:35 (its bus ends at Tišnov).',
 sim('335', 480, 'One bus: Tišnov 13:06 to Dolní Rožínka, back 14:35 by Bukov and Moravecké Pavlovice; 15:36 to Drahonín, back 16:04; 16:36 to Dolní Rožínka, back 18:35. The links Tišnov 15:21 – 15:36 and 16:31 – 16:36 are assumed (in the 28 Sep working those buses come from 312 and 332).',
     one(TIS, DRO, '13:06'), one(DRO, TIS, '14:35'), one(TIS, DRH, '15:36'), one(DRH, TIS, '16:04'), one(TIS, DRO, '16:36'), one(DRO, TIS, '18:35'), window=['13:00', '19:30']),
 sim('335 Dolní Rožínka', 480, 'One bus, as the 28 Sep working runs it: Dolní Rožínka 13:35 to Tišnov, 14:36 back, 16:28 to Tišnov, 17:36 to Drahonín; then back to Tišnov without passengers (25 minutes, as the trip out; assumed), 18:36 to Dolní Rožínka.',
     one(DRO, TIS, '13:35'), one(TIS, DRO, '14:36'), one(DRO, TIS, '16:28'), one(TIS, DRH, '17:36'), empty(DRH, TIS, 25, 'empty to Tišnov, no stops, 25 minutes as the trip out (assumed)'), one(TIS, DRO, '18:36'), window=['13:30', '19:30']), anchor='15:00')

CUR = '336'; STR, SKR = 'Strážek', 'Skryje'
line(CUR, [TIS, 'Dolní Loučky, škola', 'Žďárec, náměstí', 'Vratislávka', STR, SKR],
 'Tišnov – Předklášteří – Dolní Loučky – (Skryje) – Řikonín – Žďárec – Vratislávka – Strážek: Tišnov :38 every hour, in turn to Strážek (14:38, 16:38, 18:38; 13:08) and to Skryje (13:38, 15:38, 17:38); back from Strážek 12:41, 14:41, 15:41, from Skryje 14:02 and 16:37. Typed as its two buses run (IDS JMK vehicle working of 28 Sep 2026). Off the pattern: Tišnov 17:38 to Skryje and 18:38 to Strážek.',
 sim('336', 480, 'One bus: Strážek 12:41 to Tišnov, 13:38 to Skryje, back at once 14:02, 14:38 to Strážek, back 15:41, 16:38 to Strážek.',
     one(STR, TIS, '12:41'), one(TIS, SKR, '13:38'), one(SKR, TIS, '14:02', lay=0), one(TIS, STR, '14:38'), one(STR, TIS, '15:41'), one(TIS, STR, '16:38'), window=['12:30', '17:00']),
 sim('336 Skryje', 480, 'One bus: Tišnov 13:08 to Strážek, back 14:41, 15:38 to Skryje, back 16:37.',
     one(TIS, STR, '13:08'), one(STR, TIS, '14:41'), one(TIS, SKR, '15:38'), one(SKR, TIS, '16:37'), window=['13:00', '17:00']), anchor='15:00')

CUR = '340'; BEL, DOU, MAN = 'Běleč, Křeptov', 'Doubravník, náměstí', 'Pernštejnské Jestřabí, Maňová'
line(CUR, [LOM, BEL, DOU, MAN],
 'Lomnice – Synalov – Ochoz u Tišnova – Běleč, and once on to Doubravník and Pernštejnské Jestřabí, Maňová. One bus runs the whole afternoon and also runs 333 between Lomnice and Tišnov: 340 12:02 from Běleč on as 333 12:19 to Tišnov, 340 16:50 on as 333 17:00, 333 18:07 from Tišnov on as 340 18:30, 340 18:50 on as 333 19:00 (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec). It is typed as it runs.',
 sim('340 + 333', 480, 'Běleč 12:02 – Lomnice, on as 333 12:19 to Tišnov, 333 12:37 back to Lomnice; 13:30 Lomnice – Doubravník, 14:38 Doubravník – Maňová, 14:56 Maňová – Lomnice; Lomnice – Běleč 15:30, back 16:12 by Synalov; 16:30, back 16:50 and on as 333 17:00 to Tišnov; 333 18:07 to Lomnice and on as 340 18:30 to Běleč, back 18:50 and on as 333 19:00 to Tišnov; then empty to Běleč (about 30 minutes, estimated). One bus.',
     leg(BEL, LOM, '12:02', sp=8), leg8('333', LOM, TIS, '12:19', lay=0, sp=28), leg8('333', TIS, LOM, '12:37', lay=1, sp=29), leg(LOM, DOU, '13:30'), leg(DOU, MAN, '14:38'), leg(MAN, LOM, '14:56'),
     leg(LOM, BEL, '15:30', notvia=[DOU]), leg(BEL, LOM, '16:12', via=['Synalov']), leg(LOM, BEL, '16:30', notvia=[DOU]), leg(BEL, LOM, '16:50', sp=14), leg8('333', LOM, TIS, '17:00', lay=1, sp=44),
     leg8('333', TIS, LOM, '18:07', sp=49), leg(LOM, BEL, '18:30', lay=1, sp=15), leg(BEL, LOM, '18:50', sp=16), leg8('333', LOM, TIS, '19:00', lay=1, sp=52),
     empty(TIS, BEL, 30, 'empty to Běleč, no stops, about 30 minutes (estimated)'), window=['12:00', '19:30']))

CUR = '350'; RIK, MIL, BOR = 'Řikonín, železniční stanice', 'Milešín', 'Borovník'
line(CUR, [RIK, 'Žďárec, náměstí', BOR, MIL],
 'Řikonín – Žďárec – Borovník – Milešín: one bus, typed as it runs in the afternoon (Řikonín 13:05, 14:55, 15:45, 17:45).',
 sim('350', 480, 'Řikonín 13:05 to Milešín, back 13:48; Řikonín 14:55 to Borovník, back 15:24; Řikonín 15:45 to Milešín (by Vratislávka), back 16:38; Řikonín 17:45 to Milešín. One bus, every real trip as it runs.',
     leg(RIK, MIL, '13:05'), leg(MIL, RIK, '13:48', lay=0), leg(RIK, BOR, '14:55', notvia=[MIL]), leg(BOR, RIK, '15:24', notvia=[MIL]), leg(RIK, MIL, '15:45', lay=0), leg(MIL, RIK, '16:38'), leg(RIK, MIL, '17:45'),
     empty(MIL, RIK, 22, 'empty to Řikonín, no stops, 22 minutes as the 13:48'), window=['13:00', '18:00']))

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

CUR = '701'; UZK, MLO, POZ, HCH = 'Brno, Úzká', 'Mokrá-Horákov, lom', 'Pozořice, náměstí', 'Hostěnice, chaty'
line(CUR, [UZK, 'Mokrá-Horákov, cementárna rozcestí', MLO, HCH, POZ],
 'Úzká – Slatina – Velatice – Mokrá-Horákov, then to three ends: Mokrá-Horákov, lom (about every 30 minutes), Hostěnice, chaty and on through Hostěnice and Pozořice, Jezera to Pozořice. Out of Úzká every 15 minutes in the afternoon (:06 Pozořice, :21 and :51 Mokrá, :36 Hostěnice or Pozořice), back at no fixed minute, the buses moving between the three ends. Typed as its seven buses run (IDS JMK vehicle working of 28 Sep 2026, the same trips on 15 Dec), each trip with its own road and running time (to lom 33 to 35 minutes; back some by Mokrá-Horákov, cementárna). The 13:14 from Úzká to Pozořice, škola (702) runs on as 701 at 13:52 and that bus then runs the 15:06 to Pozořice: line "702 + 701". The Mokrá round 14:51 / 15:43 / 16:21 / 17:10 has no bus before it in the working (701 Mokrá C). The records of 1-18 Dec show six buses on 701: the seventh here is the bus of the 14:51, which in reality comes from another line. Off the pattern: Úzká 16:36, 17:06, 17:36, 18:38 to Pozořice (those buses stay there or come back later), Pozořice, škola 12:53 and 15:37.',
 sim('701 Hostěnice', 480, 'One bus: Úzká 13:21 to Hostěnice, chaty, back 14:32; 15:36 to Hostěnice, back 16:35; 18:08 to Hostěnice, back 18:53.',
     one(UZK, HCH, '13:21'), one(HCH, UZK, '14:32'), one(UZK, HCH, '15:36'), one(HCH, UZK, '16:35'), one(UZK, HCH, '18:08'), one(HCH, UZK, '18:53'), window=['13:00', '19:30']),
 sim('701 Hostěnice B', 480, 'One bus: Úzká 12:36 to Hostěnice, chaty, back 13:32; 14:36 to Hostěnice, back 15:20.',
     one(UZK, HCH, '12:36'), one(HCH, UZK, '13:32'), one(UZK, HCH, '14:36'), one(HCH, UZK, '15:20'), window=['12:30', '16:30']),
 sim('701 Mokrá', 480, 'One bus: Úzká 13:36 to Mokrá-Horákov, lom (35 minutes), back 14:25; 15:21 to lom, back 16:10; 16:51 to lom, back 18:10.',
     one(UZK, MLO, '13:36'), one(MLO, UZK, '14:25'), one(UZK, MLO, '15:21'), one(MLO, UZK, '16:10'), one(UZK, MLO, '16:51'), one(MLO, UZK, '18:10'), window=['13:30', '19:00']),
 sim('701 Mokrá B', 480, 'One bus: Úzká 14:16 to Mokrá-Horákov, lom, back 14:58; 15:51 to lom, back 16:28.',
     one(UZK, MLO, '14:16'), one(MLO, UZK, '14:58'), one(UZK, MLO, '15:51'), one(MLO, UZK, '16:28'), window=['14:00', '17:30']),
 sim('701 Pozořice', 480, 'One bus: Úzká 13:56 to Pozořice, náměstí, back 14:51 (the 14:49 from Pozořice, škola; in the 28 Sep working the 13:56 leaves Pozořice at 14:51, so this is its bus), 16:06 to Pozořice, back 17:21 (assumed link).',
     one(UZK, POZ, '13:56'), one(POZ, UZK, '14:51'), one(UZK, POZ, '16:06'), one(POZ, UZK, '17:21'), window=['13:30', '18:30']),
 sim('702 + 701', 480, 'One bus, as the 28 Sep working runs it: Úzká 13:14 – Pozořice, škola as 702, on at 13:52 as 701 back to Úzká through Hostěnice (passengers stay on; IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec); then 701 15:06 through Mokrá-Horákov and Hostěnice to Pozořice, náměstí, where the real trip ends; then back to Úzká without passengers (30 minutes, as 702 takes; assumed). The 13:14 is no slot of 702.',
     leg8('702', UZK, 'Pozořice, škola', '13:14', notvia=['Viničné Šumice, točna']), one('Pozořice, škola', UZK, '13:52'), one(UZK, POZ, '15:06'), empty(POZ, UZK, 30, 'empty to Brno, Úzká, no stops, 30 minutes as 702 takes (assumed)'), window=['13:00', '17:00']),
 sim('701 Mokrá C', 480, 'One bus: Úzká 14:51 to Mokrá-Horákov, lom (35 minutes), back 15:43; 16:21 to lom, back 17:10. The 28 Sep working shows no bus before the 14:51 and none between the 15:43 and the 16:21 (assumed, 4 minutes at Úzká).',
     one(UZK, MLO, '14:51'), one(MLO, UZK, '15:43'), one(UZK, MLO, '16:21'), one(MLO, UZK, '17:10'), window=['14:30', '17:30']))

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
CUR = '721330'; FLO = 'Praha, ÚAN Florenc'
line(CUR, [IVA, 'Třebíč, autobusové nádraží', FLO],
 'Coach Ivančice – Moravský Krumlov – Hrotovice – Třebíč – Jihlava – Humpolec – Praha, through Kraj Vysočina (Třebíč, Jihlava) to Praha: Ivančice 4:55, Praha 15:20 back to Ivančice  The 13:30 Třebíč – Praha and 18:30 Praha – Třebíč run only part of the line, on its stops.',
 sim('721330', 480, 'Praha 15:20 – Ivančice, 210 minutes, at the real minute. The way to Praha (real 4:55, 245 minutes) is not timed: the coach leaves Ivančice when it arrives. Timing it too would need a second coach. One coach.', leg(FLO, IVA, '15:20'), leg(IVA, FLO), window=['14:30', '16:30']))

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
 'Lesní Jakubov': 'One afternoon trip of 430 (Ivančice 13:41). Line 457 (Třebíčsko sheet) stops here at 14:07.',
 'Brno, Zetor - smyčka': 'One 702 trip (14:18) starts here; a Brno city stop of the Brno buses sheet.',
 'Kuřim, škola Jungmannova': 'The first stop of one 312 trip (13:48); a Kuřim town stop 5 minutes before the railway station.',
 'Modřice, Agropodnik': 'One 511 trip (15:11) to Modřice, smyčka.',
 'Modřice, uhelné sklady': 'The same 511 trip (15:11).',
 'Sobotovice, rozcestí': 'A roadside stop on one 504 trip (Ledce 15:11); Sobotovice is on 154 and 504.',
 'Moravské Bránice, u hřbitova': 'On the two Ivančice – Ořechov trips of 154 (13:59, 15:17); Moravské Bránice, železniční stanice and škola are on 154, Silůvky and Ořechov on 510.',
 'Dolní Kounice, Nové Kounice': 'On the two Dolní Kounice – Ivančice trips of 154 (13:10, 13:57); the other Dolní Kounice stops are on 154 and 512.',
 'Dolní Kounice, u Machových': 'The same two 154 trips (13:10, 13:57).',
 'Klobouky u Brna, Bohumilice': 'A stop of 610 (Vyškovsko sheet), read here only for the line 151 + 610, whose trips do not call there. On line 541 (Břeclavsko · Hodonínsko sheet), as the Vyškovsko sheet says.'}
c['owner_checks'] = [
 ['Stops on one or two trips only', 'Kuřim, škola Jungmannova; Modřice, Agropodnik and uhelné sklady; Sobotovice, rozcestí; Moravské Bránice, u hřbitova; Dolní Kounice, Nové Kounice and u Machových are left without a line: each is a town or roadside stop whose other stops are on lines here, served by one or two afternoon trips.',
  'A line every 480 for each group of trips, one bus each: 312 Kuřim, škola (13:48), 511 Agropodnik (15:11), 504 Ledce (14:40 / 15:11), 154 Ořechov (13:59, 15:17), 154 Nové Kounice (13:10 / 13:57): 5 buses.']]
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs the timetable of Tuesday 15 December 2026. IDS JMK marks most of its licences of this sheet as diversion timetables (objízdný JŘ) valid all year; they are the timetables in force.'],
 ['in', '504 and 154 diversion timetables until 31 March 2027', '504 (Rajhrad – Syrovice – Ledce – Pohořelice) and 154 (Ivančice – Dolní Kounice – Židlochovice) run on diversion timetables valid from 13 December 2026 to 31 March 2027; they are modelled as they run.'],
 ['out', 'Line 407 (Troubsko – Omice)', 'It ended on 12 December 2026; its Omice trips are now 403.'],
 ['out', 'Licences 729511 and 729514', 'Their trips moved to the other licences of 511 and 514 on 13 December 2026.']]

# ================================================================================================ (more groups above this line)
c['lines'] = LINES
c.setdefault('unmodelled', {}); c.setdefault('coverage_exceptions', {}); c.setdefault('owner_checks', []); c.setdefault('network_state', [])
# Coordinator, 18 Dec 2026: coaches are held back on every Jihomoravský page until their real coach types are read (no coach fleet data yet;
# a line without its vehicles can't be built). The design above stays for that pass.
COACH_LATER = {
 '721330': 'Coach Praha – Ivančice (one coach, Praha 15:20 – Ivančice): to come, once the operator\'s real coaches are known.',
 '721345': 'Coach Brno, Dolní nádraží – Hradec Králové (daily 16:00; back on Fridays and Sundays): to come, once the operator\'s real coaches are known.'}
COACH_NAME = {'721330': 'the coach Praha – Ivančice (721330)', '721345': 'the coach Brno – Hradec Králové (721345)'}
for k, t in COACH_LATER.items():
    if k in LINES: del LINES[k]
    c.setdefault('unmodelled', {})[k] = t
    for t_ in T.get(k, []):              # its stops that no other line serves in the afternoon get the reason on the Left out list
        for s_ in t_['S']: c.setdefault('coverage_exceptions', {}).setdefault(s_, 'A stop of %s, which is held back (below); no other line of this sheet stops here.' % COACH_NAME[k])
c['lines'] = LINES
# the wording of a designed extra bus (kraj/roster.py reads it): 302's recorded DPMB buses are used, 7537 on 302 and 7539 on a Brno buses card
c['extra_bus_why'] = {'302 U Luhu': 'extra bus: the DPMB buses recorded on 302 are used (7537 on 302, 7539 on a Brno buses card) and {op} has no free bus '
                                    'left in the register, so one designed bus: one more {ty}, its commonest type'}
# Card texts after the 2-minute turns (19 Dec 2026): the bus counts and the same-minute turns the cards named
TXT2 = {
 ('151', '151 Kobylnice'): [('The bus turns at Kobylnice in the same minute, as in the timetable.', 'The timetable turns the bus at Kobylnice in the same minute; with 2 minutes there the line takes two buses.'), (' One bus.', '')],
 ('154', '154 Medlov'): [('the bus turns at Medlov in the same minute, as in the timetable.', 'the timetable turns the bus at Medlov in the same minute; with 2 minutes there the line takes two buses.'), (' One bus.', '')],
 ('350', '350'): [('Řikonín 17:45 to Milešín. One bus, every real trip as it runs.', 'Řikonín 17:45 to Milešín. Every real trip as it runs; the 15:45 leaves Řikonín in the minute the 15:24 from Borovník arrives, so with 2 minutes there the line takes two buses.')],
 ('350', None): [('one bus, typed as it runs in the afternoon', 'typed as one bus runs it in the afternoon (two in the game: the bus turns at Řikonín at 15:45 in the same minute)')],
 ('404', '404 + 510'): [('The bus stays at Radostice 11 minutes on the way out and leaves at once on the way back, as the real one does.', 'The bus stays at Radostice 11 minutes on the way out; on the way back the timetable has it leave at once (one vehicle block at 14:29 and 17:29, not at 15:29 and 16:29), and with 2 minutes there the line takes four buses.'), (' Three buses.', ' Four buses.')],
 ('411', None): [('Two buses, typed as they run', 'Three buses, typed as they run (the third for the Deblín 15:01 and its 15:13 back)')],
 ('423', '423 Mohelno'): [('One bus: Rosice, Kamínky 13:05', 'As one bus runs it: Rosice, Kamínky 13:05'), ('', ' It reaches Tetčice at 18:12, the minute it should leave again, so with 2 minutes there the line takes two buses.')],
 ('423', None): [('so the line is typed as its six buses run', 'so the line is typed as its six buses run (seven in the game: one turn at Tetčice is too short)')],
 ('504', '504'): [(' Two buses.', ' Three buses.')],
 ('504', None): [('The bus turns at Pohořelice in the same minute, as in the timetable.', 'The timetable turns the bus at Pohořelice in the same minute; with 2 minutes there the line takes three buses.')],
 ('509', '509 Modřice'): [(' Two buses.', ' Three buses: at CTP DHL the bus waits at least 2 minutes (the typed minutes leave it 1 minute there; the real buses wait half an hour).')],
 ('710', '710'): [('One bus; it turns at Blažovice at once and at Šlapanice in 2 minutes, as in the timetable.', 'Two buses: the timetable turns one bus at Blažovice at once and at Šlapanice in 2 minutes; with 2 minutes at Blažovice too one bus is not enough.')],
 ('710', None): [('One bus turning at Blažovice in the same minute.', 'In the timetable one bus turns at Blažovice in the same minute; with 2 minutes there the line takes two.')],
}
for (L_, sn_), reps_ in TXT2.items():
    o_ = LINES[L_] if sn_ is None else next(x for x in LINES[L_]['sim'] if x['name'] == sn_)
    k_ = 'note' if sn_ is None else 'why'
    for a_, b_ in reps_:
        if not a_: o_[k_] += b_; continue
        assert a_ in o_[k_], (L_, sn_, a_); o_[k_] = o_[k_].replace(a_, b_, 1)
# Switching joins recounted with 2-minute turns (coordinator round 3, 19 Dec 2026)
TXT3 = {
 ('321', '321 + 320'): [('', ' A switching join (no IDS JMK vehicle block where the number changes, everyone changes): joined 3 buses, apart 4 (321 two, 320 two), counted with 2-minute turns, so joined.')],
 ('321', None): [('As one circuit 3 buses; 321 and 320 apart, each with its trips as they run, would need 4.', 'As one circuit 3 buses; 321 and 320 apart, each with its trips as they run, would need 4 (counted with 2-minute turns).')],
 ('423', '423 Mohelno'): [('', ' The bus changes number at Javůrek (14:39 → 16:15) and Domašov (17:12 → 17:39) with no IDS JMK vehicle block (everyone changes): joined 2 buses, apart 3 (423 two, 401 one), counted with 2-minute turns, so joined.')],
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
 ('151', '151 Kobylnice', 1, 'Kobylnice, obecní úřad'),
 ('154', '154 Medlov', 1, 'Medlov'),
 ('350', '350', 4, 'Řikonín, železniční stanice'),
 ('404', '404 + 510', 3, 'Radostice, kostel'),
 ('423', '423 Mohelno', 5, 'Tetčice, železniční stanice'),
 ('504', '504', 1, 'Pohořelice, náměstí'),
 ('509', '509 Modřice', 0, 'Modřice, CTP DHL'),
 ('710', '710', 1, 'Blažovice, hostinec')]
for L_, sn_, i_, fr_ in TURN2:
    g_ = next(x for x in LINES[L_]['sim'] if x['name'] == sn_)['legs'][i_]
    assert g_['fr'] == fr_ and not g_.get('untimed'), (L_, sn_, i_, g_['fr'])
    g_['lay'] = 2
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

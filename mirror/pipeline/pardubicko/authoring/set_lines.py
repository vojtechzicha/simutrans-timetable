"""The line designs of the Pardubicko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 (11 Dec 2026, timetable of Tue 15 Dec 2026); the reasoning is in
method-check-2026-12-11.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
A trip is named by its number, or by 'lic/number' where two licences of one line share trip numbers (200, 607).
Edit and rerun scripts/run.py."""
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
        k.update(stops=t['S'][i:j + 1], rt=t['times'][j] - t['times'][i])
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
def empty(fr, to, rt, note):
    """a run without passengers back to where the next real trip starts (the real bus does it too); no stops on the way"""
    return dict(fr=fr, to=to, untimed=True, stops=[fr, to], rt=rt, note=note)
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[S(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

PH, VM = 'Poběžovice u Holic, točna', 'Vysoké Mýto, autobusové nádraží'
PA, HK, HO, HJ = 'Pardubice, Hlavní nádraží', 'Hradec Králové, Terminál HD', 'Holice, autobusové nádraží', 'Horní Jelení, náměstí'
PRA, PRZ, PRJ = 'Přelouč, autobusové nádraží', 'Přelouč, železniční stanice', 'Přelouč, Jaselská'
RB, SY, CH = 'Rohovládova Bělá, BUS terminál', 'Syrovátka, železniční stanice Dobřenice', 'Chrudim, autobusová stanice'
# ------------------------------------------------------------------------------------------------ Pardubice - Hradec Králové
CUR = '600'
line(CUR, [PA, 'Opatovice nad Labem, Pohřebačka', HK],
 'Hourly Pardubice – Hrobice – Opatovice – Hradec Králové: Pardubice :35, Hradec Králové :40 (the 14:42 two minutes later). Extra buses leave Hradec Králové at 14:10 and 15:10 and Pardubice at 14:05; the 14:05 and the 17:35 take the faster road without Březhrad and Pohřebačka, and the next bus after 15:35 leaves at 16:50. These are off the pattern.',
 sim('600', 60, 'Pardubice – Staré Hradiště – Hrobice – Opatovice – Březhrad – Hradec Králové, 46 to 47 minutes.', leg(PA, HK, 35), leg(HK, PA, 40)))
CUR = '601'
line(CUR, [PA, 'Kunětice', HK],
 'About hourly Pardubice – Ráby – Dříteč – Vysoká nad Labem – Hradec Králové, at no fixed minute: Pardubice 12:35, 13:35, 14:32, 15:35, 16:40, 17:30, 18:37; Hradec Králové 12:30, 13:25, 14:45, 15:45, 16:35, 18:35. Trips differ in the villages they take in: Kunětice, Golf Resort, Bohumileč, Újezd u Sezemic and Borek on some, Ohrazenice and Staré Hradiště, obecní úřad on others. The 16:40 and 17:30 are 5 minutes off the :35, the 13:25 and 16:35 10 minutes off the :45.',
 sim('601', 60, 'Out of Pardubice as the 15:35, through Ohrazenice, Staré Hradiště, obecní úřad, Kunětice, the golf resort, Bohumileč, Újezd u Sezemic and Borek (66 minutes); back as the 15:45, through Borek, Újezd u Sezemic, Bohumileč, the golf resort and Němčice, rybníček (61 minutes).', leg(PA, HK, 35, sp=15), leg(HK, PA, 45, sp=16)))
CUR = '617'; CE, OP = 'Čeperka, obecní úřad', 'Opatovice nad Labem, obecní úřad'
line(CUR, [HK, OP, CE],
 'One afternoon bus from Hradec Králové: 13:25 to Čeperka, back at 14:00; 15:10 to Opatovice, back at 15:52.',
 sim('617', 480, 'Hradec Králové – Libišany – Opatovice – Čeperka and back, then Hradec Králové – Opatovice and back, the real 13:25, 14:00, 15:10 and 15:52. One bus.',
     leg(HK, CE, '13:25'), leg(CE, HK, '14:00'), leg(HK, OP, '15:10', notvia=[CE]), leg(OP, HK, '15:52', notvia=[CE]), window=['13:20', '16:20']))
CUR = '700'
line(CUR, [PA, CH],
 'Pardubice – Chrudim about every 30 minutes, more often from Pardubice 13:00–14:00 and from Chrudim 14:00–15:00 (school extras): Pardubice 13:00, 13:15, 13:30, 13:45, 14:00, 14:45, 15:10, 15:30, 15:50, 16:10, 16:35, 17:05, 17:38, 18:02, 18:32; Chrudim 13:35, 13:50, 14:02, 14:14, 14:33, 14:38, 14:50, 15:05, 15:35, 16:05, 16:20, 16:40, 17:05, 17:35, 18:05, 18:30. From 16:30 both ends run at :05 and :35, which is the pattern here; the school extras and the 20-minute spacing at Pardubice 15:10–16:10 are off the pattern.',
 sim('700', 30, 'Pardubice – Mikulovice – Chrudim, 25 to 26 minutes, every 30 minutes from both ends.', leg(PA, CH, 5), leg(CH, PA, 5)), anchor='17:00')
CUR = '701'; ZS = 'Pardubice, zdravotnická škola'
line(CUR, [CH, ZS],
 'Every four hours: Chrudim 13:18, 17:18, 21:18 and Pardubice, zdravotnická škola 14:16, 18:16, 22:16 (in the morning 5:18, 7:20 and 6:16, 7:51). The 14:43 arrival at Chrudim goes on as 700 at 14:50.',
 sim('701', 240, 'Chrudim – Mikulovice – Ostřešany – Nemošice – Pardubice, zdravotnická škola, 23 to 27 minutes. One bus.', leg(CH, ZS, '13:18'), leg(ZS, CH, '14:16')))
CUR = '716'; UMA = 'Rybitví, Uma'
line(CUR, [CH, UMA],
 'One afternoon trip each way: Chrudim 13:05 to Rybitví, back at 14:16 (in the morning 5:05 and 6:40). The bus comes to Chrudim as 700 (12:57) and leaves again as 700 at 15:05.',
 sim('716', 480, 'Chrudim – Pardubice – Semtín – Rybitví, Uma, the real 13:05 and 14:16, 35 and 39 minutes.', leg(CH, UMA, '13:05'), leg(UMA, CH, '14:16')))
# ------------------------------------------------------------------------------------------------ Pardubice - east
CUR = '200'; RN = 'Rychnov nad Kněžnou, nemocnice'
line(CUR, [PA, HO, 'Borohrádek, autobusová stanice', RN],
 'Every two hours Pardubice – Holice – Borohrádek – Kostelec nad Orlicí – Rychnov nad Kněžnou, run in turn by CAR - TOUR (650200) and Transdev (661200): Pardubice 12:05, 14:07, 16:10, 18:07; Rychnov 12:02, 14:02, 16:02, 18:09. The trips take 107 to 118 minutes. The 17:02 from Rychnov goes only to Borohrádek; the 14:07 skips Borohrádek, železniční stanice and the 18:07 ends at Rychnov, střed.',
 sim('200', 120, 'Pardubice :10 as the 16:10 (107 minutes), Rychnov nad Kněžnou, nemocnice :02 as the 16:02 (113 minutes), through Sezemice, Holice, Borohrádek, Kostelec and Vamberk. Two buses, one of each operator in real life.',
     leg(PA, RN, 10, sp='650200/7'), leg(RN, PA, 2, sp='661200/7')))
CUR = '603'; BS, SP, SZ, SH = 'Býšť, škola', 'Sezemice, pošta', 'Sezemice, zámostí', 'Sezemice, Havlíčkova'
BE, VC, BU = 'Býšť, Bělečko', 'Vysoké Chvojno, Soběslavova', 'Bukovina nad Labem'
line(CUR, [PA, SZ, SP, BS, BE, VC],
 'The same buses run 603 and the Sezemice loop 680. A bus goes out of Pardubice to Býšť and its villages, comes back as far as Sezemice, runs the 680 loop through Koloděje, Veská and Počaply (the short loop goes out to Počaply, Chalupy and back to Sezemice, zámostí) and then goes back to Pardubice. Each 680 trip starts within a few minutes of a 603 arrival at Sezemice (13:39 / 13:40, 14:36 / 14:40, 15:29 / 15:35, 17:30 / 17:42) and is followed by a 603 departure (13:08 / 13:10, 14:06 / 14:10, 14:59 / 15:07, 15:58 / 16:03, 17:59 / 18:05). Three buses do this in the afternoon, each its own sequence of trips; each is a Simutrans line that repeats every eight hours.',
 sim('603 + 680', 480, 'Pardubice 13:47 to Vysoké Chvojno, back at 14:55 to Sezemice, the long 680 loop at 15:35, Sezemice 16:03 to Pardubice; Pardubice 16:18 to Bělečko, back at 17:08 to Sezemice, the short 680 loop at 17:42, Sezemice, zámostí 18:05 to Pardubice; Pardubice 18:22 to Býšť, hostinec, back at 18:55 to Sezemice, then empty to Pardubice. All real minutes. One bus.',
     leg(PA, VC, '13:47', sp=29), leg(VC, SP, '14:55', sp=34), leg8('680', SP, SP, '15:35', sp=7), leg(SP, PA, '16:03', sp=30),
     leg(PA, BE, '16:18', sp=43, lay=0), leg(BE, SP, '17:08', sp=42, lay=0), leg8('680', SP, SZ, '17:42', stops=path(9, '680'), rt=17), leg(SZ, PA, '18:05', sp=44),
     leg(PA, 'Býšť, hostinec', '18:22', sp=47), leg('Býšť, hostinec', SP, '18:55', sp=54), empty(S(SP), S(PA), 18, 'empty, no stops on the way'), window=['13:40', '19:10']),
 sim('603 + 680 Bukovina', 480, 'The 680 loop at 12:50 to Sezemice, zámostí, 13:10 to Bukovina, back at 13:27, the long 680 loop at 13:40, Sezemice 14:10 to Pardubice; Pardubice 14:50 to Bělečko, back at 15:48 to Pardubice; Pardubice 17:22 through Vysoké Chvojno to Holice, then empty to Sezemice. All real minutes. One bus.',
     leg8('680', SP, SZ, '12:50', stops=path(19, '680'), rt=18), leg(SZ, BU, '13:10', sp=13), leg(BU, SP, '13:27', sp=4), leg8('680', SP, SP, '13:40', sp=11), leg(SP, PA, '14:10', sp=32),
     leg(PA, BE, '14:50', sp=35), leg(BE, PA, '15:48', sp=38), leg(PA, HO, '17:22', sp=45), empty(S(HO), S(SP), 25, 'empty, no stops on the way'), window=['12:45', '18:05']),
 sim('603 + 680 Býšť', 480, 'Pardubice 12:22 to Býšť, škola; the school trips Býšť 13:12 to Sezemice, pošta, Sezemice, Havlíčkova 13:40 back to Býšť and 14:11 to Havlíčkova; the 680 loop at 14:40 to Sezemice, zámostí, 15:07 to Pardubice; Pardubice 15:20 to Holice, then empty to Pardubice. All real minutes. One bus. Between the 13:35 arrival at Sezemice, pošta and the 13:40 from Havlíčkova the bus moves one stop.',
     leg(PA, BS, '12:22', sp=21), leg(BS, SP, '13:12', sp=24), leg(SH, BS, '13:40', sp=27), leg(BS, SH, '14:11', sp=28), leg8('680', SH, SZ, '14:40', stops=path(13, '680'), rt=19),
     leg(SZ, PA, '15:07', sp=26), leg(PA, HO, '15:20', sp=39), empty(S(HO), S(PA), 35, 'empty, no stops on the way'), window=['12:20', '16:15']))
CUR = '680'
line(CUR, [SP, SZ], 'On the card of 603: the same buses run both.')
CUR = '608'; CR = 'Chrast, náměstí'; UZ = 'Uhersko, železniční stanice'
line(CUR, [PA, 'Hrochův Týnec, Stíčany, hostinec', CR],
 'Hourly Pardubice – Úhřetická Lhota – Hrochův Týnec – Rosice – Chrast in the early afternoon: Pardubice :10 (13:10 to 16:10, then 18:10), Chrast :50 (12:50, 13:50, 14:50, then 16:52). Every trip takes in a different set of villages between Dvakačovice and Chrast (the 16:10 also through Rosice, škola and pošta). The buses of the odd hours go on at Chrast as 782 (CAR - TOUR, Chrudimsko) to Uhersko and back: 14:05 / 14:08 and 16:11 / 16:15, back at Chrast 15:46 and 17:41; the 18:10 goes on at 19:02 as 782 to Chroustovice, and the 782 from Chroustovice (13:43) goes back at 13:50 as 608.',
 sim('608', 120, 'Pardubice in even hours through Úhřetice, Vejvanovice, Stíčany, Trojovice, Přestavlky, kaple, Zájezdec and Řestoky as the 14:10 (57 minutes); Chrast in even hours through Rosice, škola, Řestoky, Zájezdec, Přestavlky, zámek, Hrochův Týnec and Stíčany as the 12:50 (58 minutes). Two buses.',
     leg(PA, CR, '14:10', sp=15), leg(CR, PA, '12:50', sp=14)),
 sim('608 + 782', 480, 'Pardubice 13:10 and 15:10 as 608 through Dolní Bezděkov, Hrochův Týnec, náměstí, Trojovice, hřiště and Řestoky (55 to 61 minutes); on at Chrast at 14:08 and 16:15 as 782 through Rosice, Bor u Chroustovic and Chroustovice to Uhersko (33 to 34 minutes), back at 15:15 and 17:13 (28 to 31 minutes); then empty from Chrast to Pardubice. All real minutes. Two buses.',
     leg(PA, CR, ['13:10', '15:10'], sp=13), leg8('782', CR, UZ, ['14:08', '16:15'], sp=13), leg8('782', UZ, CR, ['15:15', '17:13'], sp=16), empty(S(CR), S(PA), 45, 'empty, no stops on the way'), window=['13:00', '17:50']))
CUR = '782'
line(CUR, [CR, UZ], 'On the card of 608: the 608 buses run its Uhersko trips; its other trips are on the Chrudimsko sheet.')
CUR = '609'; OM = 'Ostřetín, Vysoká u Holic, motorest'
line(CUR, [PA, 'Dašice, náměstí', OM, HJ],
 'Pardubice – Dašice – Dolní Roveň – Ostřetín – Jaroslav – Horní Jelení. Out of Pardubice hourly at :35: in even hours to Horní Jelení (14:40, 16:35) or only to Jaroslav (12:35, 18:37), in odd hours to Jaroslav or Ostřetín (13:35, 15:35). Back from Horní Jelení every two hours (12:40, 14:38, 16:32, 18:32). The buses of the odd hours do not come back: the 13:35 ends at Jaroslav at 14:27 and goes on at 14:29 as 611 to Holice, the 15:35 ends at Ostřetín at 16:24 and goes on at 16:25 as 611 to Holice. In the morning two buses come from Holice as 611 and go on as 609 (Ostřetín 5:08 / 5:09, Jaroslav 5:34 / 5:35). Short trips: Dašice 13:40 and 16:27 to Pardubice. The 14:40 goes through Dašice, Mrazírny instead of Lány u Dašic.',
 sim('609', 120, 'Pardubice – Dašice – Lány u Dašic – Dolní Roveň – Ostřetín – Jaroslav – Horní Jelení as the 16:35 (58 minutes), back as the 16:32 (53 minutes); Pardubice and Horní Jelení in even hours. The 12:35 and 18:37 at this minute end at Jaroslav; the 12:40 and 14:38 back are 8 and 6 minutes off. Two buses.', leg(PA, HJ, '16:35', sp=19), leg(HJ, PA, '16:32')),
 sim('609 + 611', 120, 'Pardubice in odd hours to Ostřetín, Vysoká u Holic, motorest (49 minutes), on as 611 to Holice (9 minutes), then empty back to Pardubice. One bus. Jaroslav, where the 13:35 really ends, is on the line above.',
     leg(PA, OM, '15:35', notvia=[HJ]), leg8('611', OM, HO, '16:25'), empty(HO, PA, 35, 'empty, no stops on the way')))
CUR = '610'
line(CUR, [PA, 'Sezemice, pošta', HO, HJ],
 'Pardubice – Sezemice – Holice, some trips on to Horní Jelení. From Pardubice to Holice 12:32, 13:32, 14:32, 17:07, to Horní Jelení 13:02, 15:02, 15:32, 16:32, 17:37, 18:37; from Holice 13:47, 14:17, 15:49, 16:20, 16:50, from Horní Jelení 12:30, 14:30, 18:04. One bus runs Pardubice 12:32 to Holice, the town line 613 to Poběžovice and back (13:15, 13:30), Holice 13:47 to Pardubice, Pardubice 14:32 to Holice, 611 to Vysoké Mýto and back (15:16, 15:46) and Holice 16:20 to Pardubice. The Horní Jelení buses of 16:32 and 18:37 go on there as 615 to Holice (17:30 / 17:34, 19:30 / 19:35); the 15:32 goes on as 615 to Choceň (16:30 / 16:31), comes back at 17:30 and returns at 18:04 as 610. Five morning trips start at Horní Jelení. The Holice trips go through Sezemice, Havlíčkova and Časy, the Horní Jelení trips through Sezemice, pošta and Choteč (the 15:32, 17:37 and 18:37 do not stop at Sezemice, pošta).',
 sim('610 + 613 + 611', 480, 'The real sequence of one bus, 12:32 to 16:56: Pardubice 12:32 to Holice (41 minutes), 613 13:15 to Poběžovice and 13:30 back, Holice 13:47 to Pardubice (39 minutes), Pardubice 14:32 to Holice, 611 15:16 to Vysoké Mýto and 15:46 back, Holice 16:20 to Pardubice (36 minutes). One bus.',
     leg(PA, HO, '12:32', sp=31), leg8('613', HO, PH, '13:15', sp=9), leg8('613', PH, HO, '13:30', sp=10), leg(HO, PA, '13:47', sp=42),
     leg(PA, HO, '14:32', sp=43), leg8('611', HO, VM, '15:16'), leg8('611', VM, HO, '15:46'), leg(HO, PA, '16:20', sp=52), window=['12:30', '17:00']),
 sim('610 Horní Jelení', 480, 'Pardubice 13:02 and 15:02 to Horní Jelení (58 minutes), Horní Jelení 12:30 and 14:30 to Pardubice (56 minutes), the real trips. Two buses.',
     leg(PA, HJ, ['13:02', '15:02']), leg(HJ, PA, ['12:30', '14:30']), window=['12:30', '15:30']),
 sim('610 + 615', 480, 'Pardubice 16:32 and 18:37 to Horní Jelení as 610 (58 and 53 minutes; typed as 56; the 18:37 goes through Sezemice, Havlíčkova and Časy), on as 615 at 17:34 and 19:35 to Holice (13 minutes), then empty to Pardubice. One bus.',
     leg(PA, HJ, ['16:32', '18:37'], stops=path(49), rt=56), leg8('615', HJ, HO, ['17:34', '19:35'], sp=2, lay=1), empty(S(HO), S(PA), 35, 'empty, no stops on the way'), window=['16:30', '19:50']))
CUR = '611'; VM = 'Vysoké Mýto, autobusové nádraží'
line(CUR, [HO, VM], 'On the cards of 610 and 609: the Holice 15:16 to Vysoké Mýto and 15:46 back is run by a 610 bus (arrives at Holice 15:13), the Jaroslav 14:29 and Ostřetín 16:25 to Holice by 609 buses.')
CUR = '612'; BZ = 'Borohrádek, železniční stanice'
line(CUR, [HO, BZ, HJ],
 'One afternoon bus: Holice 13:46 through Borohrádek, Zdelov and Čermná to Horní Jelení (14:55), back to Holice as 615 at 15:00, then Holice 15:46 to Borohrádek, železniční stanice and back at 16:22. The school trips to Holice, Koudelka run at midday.',
 sim('612 + 615', 480, 'The real sequence of the bus: Holice 13:46 to Horní Jelení as 612 (69 minutes), back at 15:00 as 615 (15 minutes), Holice 15:46 to Borohrádek and back at 16:22. One bus.',
     leg(HO, HJ, '13:46'), leg8('615', HJ, HO, '15:00', notvia=['Choceň, železniční stanice']), leg(HO, BZ, '15:46'), leg(BZ, HO, '16:22')))
CUR = '613'
line(CUR, [HO, PH],
 'Hourly in the afternoon: Holice 13:15, 14:18, 15:22, 16:20, 17:18, Poběžovice 13:30, 14:35, 15:33, 16:35, 17:35. The 13:15 round is run by a 610 bus (on the card of 610). The 14:35, 16:35 and 17:35 from Poběžovice skip Podlesí and Pod Homolí.',
 sim('613', 480, 'Holice – Podlesí – Poběžovice u Holic, točna and back at the real 14:18 / 14:35, 15:22 / 15:33, 16:20 / 16:35 and 17:18 / 17:35, 7 to 11 minutes; at Poběžovice the 15:22 turns in the same minute. One bus.',
     leg(HO, PH, ['14:18', '15:22', '16:20', '17:18']), leg(PH, HO, ['14:35', '15:33', '16:35', '17:35'], sp=12, lay=0), window=['14:15', '17:45']))
CUR = '614'; RS, JN = 'Radhošť, Sedlíšťka', 'Jaroslav, náves'
line(CUR, [HJ, JN, RS],
 'One afternoon bus from Horní Jelení: 14:02 through Jaroslav, Týnišťko and Radhošť to Sedlíšťka, back at 14:26 (11 minutes); 15:58 to Jaroslav, back at 16:06. The bus comes as 610 (Horní Jelení 14:00) and leaves at 14:38 as 609.',
 sim('614', 480, 'Horní Jelení – Jaroslav – Týnišťko – Radhošť – Sedlíšťka (24 minutes) and back (11 minutes), then Horní Jelení – Jaroslav and back, the real 14:02, 14:26, 15:58 and 16:06. At Sedlíšťka the bus turns in the same minute, as in the timetable. One bus.',
     leg(HJ, RS, '14:02', sp=4), leg(RS, HJ, '14:26', sp=1, lay=0), leg(HJ, JN, '15:58', sp=2), leg(JN, HJ, '16:06', sp=7)))
CUR = '615'; CZ = 'Choceň, železniční stanice'
line(CUR, [HO, HJ, CZ],
 'Holice – Ostřetín – Horní Jelení – Újezd u Chocně – Choceň about every two hours: Holice 12:50 and 14:45, Choceň 13:45, 15:35 and 17:30 (the 17:30 ends at Horní Jelení). Short trips Horní Jelení – Holice (15:00, 17:34, 19:35) and Horní Jelení – Choceň (16:31) are buses of 612 and 610 that change number at Horní Jelení: the 15:00 is on the card of 612, the 17:34 and 19:35 on the card of 610.',
 sim('615', 120, 'Holice – Horní Jelení – Choceň, železniční stanice, 40 to 44 minutes, at the real 14:45 and 15:35. One bus.', leg(HO, CZ, '14:45'), leg(CZ, HO, '15:35'), window=['13:40', '15:40']))
CUR = '616'; TR = 'Trusnov'
line(CUR, [HO, 'Uhersko', TR],
 'Holice – Dolní Roveň – Uhersko – Trusnov: Holice 13:20 and 14:50, Trusnov 13:50 and 15:23. Other afternoon trips: Holice 12:20 to Moravany, Čeradice and back at 13:03; Uhersko, železniční stanice 13:18 to Holice; Holice 16:20 to Uhersko, on to Dašice at 16:41.',
 sim('616', 90, 'Holice – Roveňsko – Dolní Roveň – Uhersko – Trusnov, out as the 14:50 (30 minutes), back without Roveňsko as the 15:23 (21 minutes). One bus.', leg(HO, TR, '14:50', sp=13), leg(TR, HO, '15:23')),
 sim('616 Čeradice', 480, 'Holice – Uhersko – Moravany, Čeradice, the real 12:20 (40 minutes) and 13:03 (26 minutes). One bus.', leg(HO, 'Moravany, Čeradice', '12:20', sp=9), leg('Moravany, Čeradice', HO, '13:03', sp=10)))
CUR = '650'; DA = 'Dašice, náměstí'
line(CUR, [HO, 'Býšť, hostinec', HK, DA],
 'Hourly Holice – Vysoké Chvojno – Býšť – Hradec Králové in the early afternoon: Holice 12:45, 14:45, 15:45 (the 13:45 only to Býšť, Koliba), Hradec Králové 14:25, 15:35, 16:25. The 12:45 and 13:45 also go round Bělečko and Hoděšovice (these stops are on 603). Hradec Králové 12:25 and 18:25 run on through Holice to Dašice; short trips Holice – Býšť (16:35, back 17:00) and Holice – Dašice (15:30). The 12:25 reaches Dašice at 13:35 and goes on as 609 at 13:40.',
 sim('650', 60, 'Holice – ZŠ – Vysoké Chvojno – Chvojenec – Býšť – Koliba – Nový Hradec Králové – Hradec Králové as the 15:45 (53 minutes); back as the 16:25 (48 minutes). The 14:45 skips Nový Hradec Králové. Three buses.',
     leg(HO, HK, 45, sp=21), leg(HK, HO, 25)))
# ------------------------------------------------------------------------------------------------ Pardubice - west, Přelouč
CUR = '602'; DB, LB = 'Dobřenice, bytovky', 'Lázně Bohdaneč, autobusové nádraží'
line(CUR, [PA, 'Staré Ždánice, střed', DB, SY],
 'Pardubice – Stéblová – Staré Ždánice – Dobřenice. One bus runs the afternoon: Pardubice 11:45 and 13:40 to Dobřenice, back at 12:33 and 14:35; Pardubice 15:16 to Syrovátka, where it goes on at 15:57 as 635 to Rohovládova Bělá; back from there at 16:48 as 635 and on from Syrovátka at 17:00 as 602 to Pardubice. Every 602 trip to or from Syrovátka runs on as 635 (also 4:55 / 5:00 and 6:50 / 6:53 in the morning). The 17:10 from Pardubice also goes on at 18:00 as 635 to Rohovládova Bělá, where the bus ends its day. The 18:45 to Stéblová and back is off the pattern. Back at Pardubice at 19:23 the bus goes on as 650604 to Třemošnice.',
 sim('602 + 635', 480, 'The real sequence of the bus, 11:45 to 17:39, Dobřenice twice, then through to Rohovládova Bělá as 635 and back. One bus.',
     leg(PA, DB, '11:45', sp=5), leg(DB, PA, '12:33', sp=8), leg(PA, DB, '13:40', sp=7), leg(DB, PA, '14:35', sp=10),
     leg(PA, SY, '15:16', sp=9), leg8('635', SY, RB, '15:57', sp=16), leg8('635', RB, SY, '16:48', sp=5), leg(SY, PA, '17:00', sp=12), window=['11:40', '17:40']))
CUR = '635'
line(CUR, [LB, RB, 'Dobřenice, škola', SY],
 'Lázně Bohdaneč – Neratov – Přelovice – Vlčí Habřina – Rohovládova Bělá – Kasalice – Pravy – Dobřenice. One bus at midday: Lázně Bohdaneč 12:40 to Dobřenice, škola, back at 13:16; Lázně Bohdaneč 14:36 to Syrovátka and on at 15:12 to Rohovládova Bělá. The trips Syrovátka – Rohovládova Bělá at 15:57, 16:48 and 18:00 are 602 buses: on the card of 602.',
 sim('635', 480, 'The real 12:40, 13:16, 14:36 and 15:12, 13 to 36 minutes; then empty back to Lázně Bohdaneč. At Syrovátka the bus turns in the same minute. One bus.',
     leg(LB, 'Dobřenice, škola', '12:40', sp=1), leg('Dobřenice, škola', LB, '13:16', sp=4), leg(LB, SY, '14:36', sp=3), leg(SY, RB, '15:12', sp=6, lay=0),
     empty(S(RB), S(LB), 20, 'empty, no stops on the way'), window=['12:30', '15:30']))
CUR = '605'; SO, HMN, HMD, CHN = 'Sovolusky', 'Heřmanův Městec, náměstí', 'Heřmanův Městec, nádraží', 'Choltice, náměstí'
line(CUR, [PA, CHN, SO, HMD],
 'Pardubice – Barchov – Bezděkov – Choltice, then on to Sovolusky through Lipoltice or to Heřmanův Městec through Svojšice and Stojice. From Pardubice 13:05, 14:37, 17:15 to Sovolusky and 15:40 to Heřmanův Městec; to Pardubice from Heřmanův Městec 12:50 and 14:32, from Sovolusky 14:03 and 16:38. Short trips at Choltice: Sovolusky 15:47 to Choltice and back at 16:16. The 14:32 and the 16:35 (to Choltice) from Heřmanův Městec, nádraží are run by the buses of 650604 (Chrudimsko) from Pardubice: they arrive at 14:30 and 16:30. The 13:51 Choltice – Svojšice and back is a 627 bus: on the card of 627.',
 sim('605', 160, 'Pardubice 14:37 through Staré Jesenčany, Choltice, Svojšice and Lipoltice to Sovolusky (66 minutes), Sovolusky 15:47 to Choltice, Choltice 16:16 back to Sovolusky, Sovolusky 16:38 through Choltice and Starý Mateřov to Pardubice (35 minutes). All real minutes; the next round from Pardubice is 17:17 (real 17:15). One bus.',
     leg(PA, SO, '14:37', sp=15), leg(SO, CHN, '15:47', sp=26), leg(CHN, SO, '16:16', sp=27), leg(SO, PA, '16:38', sp=20), window=['14:30', '17:15']),
 sim('605 Heřmanův Městec', 240, 'Pardubice 15:40 through Staré Jesenčany, Choltice, Svojšice and Stojice to Heřmanův Městec (57 minutes); Heřmanův Městec 12:50 through Stojice, Jeníkovice, závodiště and Teplého to Pardubice (55 minutes). One bus.',
     leg(PA, HMN, '15:40', sp=17), leg(HMN, PA, '12:50', sp=14), window=['12:40', '16:40']),
 sim('604 + 605', 480, 'Pardubice 13:54 to Heřmanův Městec, nádraží as 650604 through Mikulovice, Třibřichy and Rozhovice (36 minutes), on at 14:32 as 605 through Stojice, Choltice and Starý Mateřov to Pardubice (58 minutes); Pardubice 15:54 again as 650604, on at 16:35 as 605 through Stojice and Svojšice to Choltice (14 minutes), then empty to Pardubice. All real minutes. One bus.',
     leg8('604', PA, HMD, '13:54', sp=17), leg(HMD, PA, '14:32', sp=18), leg8('604', PA, HMD, '15:54', sp=25), leg(HMD, CHN, '16:35', sp=22), empty(S(CHN), S(PA), 25, 'empty, no stops on the way'), window=['13:50', '17:15']))
CUR = '604'
line(CUR, [PA, HMD], 'On the cards of 605 and 627: the Pardubice 13:54 and 15:54 to Heřmanův Městec go on there as 605, and the 18:02 from Heřmanův Městec is the 627 bus from Přelouč. Its other trips are on the Chrudimsko sheet.')
CUR = '607'; CHL = 'Chlumec nad Cidlinou, železniční stanice'
line(CUR, [PA, 'Lázně Bohdaneč, autobusové nádraží', RB, CHL],
 'Hourly Pardubice – Lázně Bohdaneč – Rohovládova Bělá – Vápno – Chlumec nad Cidlinou, run by UMBRELLA (650607) and BusLine KHK (611607): Pardubice :10 to :13 (14:10, 15:10, 16:13, 17:13), Chlumec :45 (12:45, 14:45, 15:45, 16:45, 17:45). The 16:45 from Chlumec ends at Rohovládova Bělá, the 13:13 from Pardubice at Vápno (back at 14:07). In the morning the 6:00 from Pardubice runs on from Chlumec at 7:10 as 611151 to Nový Bydžov.',
 sim('607', 60, 'Pardubice – Semtín – Lázně Bohdaneč – Křičeň – Bukovka – Rohovládova Bělá – Vápno – Chlumec, out through Křičeň as the 17:13 (66 minutes), back without it (65 minutes). Every hour the bus runs the whole way, also where the real 16:45 ends at Rohovládova Bělá. Three buses.',
     leg(PA, CHL, 10, stops_via=['Křičeň']), leg(CHL, PA, 45, core_to=RB)))
CUR = '620'
line(CUR, [PRA, 'Lázně Bohdaneč, autobusové nádraží', HK],
 'Přelouč – Lázně Bohdaneč – Dolany – Staré Ždánice – Hradec Králové, at no fixed minute: Přelouč 12:40, 14:33, 15:25, 16:40, 18:30; Hradec Králové 12:35, 14:40, 15:45, 16:40, 18:45. The 15:25 and 16:40 from Přelouč go through Lohenice and Mělice, the others through Břehy and Přelovice. Short trips: Přelouč 13:38 to Lázně Bohdaneč, back at 14:23 through Živanice, Dědek; Přelouč 14:10 to Mělice and back at 14:21.',
 sim('620', 60, 'Přelouč – Lohenice – Mělice – Živanice – Lázně Bohdaneč – Hradec Králové (56 minutes), back through Přelovice, hájovna and Břehy (54 minutes). Hourly at :40 from both ends, near the real minutes but not on them; the 14:33 counted on the 14:40 goes through Břehy and Přelovice. Two buses.', leg(PRA, HK, 40, stops_via=['Přelouč, Mělice']), leg(HK, PRA, 40)),
 sim('620 Lázně Bohdaneč', 480, 'Přelouč, autobusové nádraží 13:44 (the real 13:38 from Jaselská) to Lázně Bohdaneč, back at 14:23 through Živanice, Dědek to the bus station, the real trips. One bus.', leg(PRA, LB, '13:44', sp=17), leg(LB, PRA, '14:23', sp=36), window=['13:30', '14:45']))
CUR = '621'; BV, LCH = 'Kladruby nad Labem, Bílé Vchynice, točna', 'Labské Chrčice'
line(CUR, [PRZ, 'Kladruby nad Labem, hřebčín', BV, LCH],
 'Přelouč – Semín – Kladruby nad Labem, then on to Bílé Vchynice (through Tetov and Hlavečník) or to Labské Chrčice (through Řečany or Selmice). From Přelouč 14:25, 16:25 to Bílé Vchynice, 15:21, 17:25 to Labské Chrčice, 18:25 to Hlavečník; back from Bílé Vchynice 13:07, 15:07, 17:00, from Labské Chrčice 14:54, 16:12, 17:54. Short trips around Řečany and Selmice (Řečany 12:40, 13:40, 14:40; Selmice 14:10) are run by buses that also run 623: the 623 to Zdechovice arrives at Řečany at 14:36 and the bus leaves as 621 at 14:40.',
 sim('621 Bílé Vchynice', 120, 'Přelouč, autobusové nádraží 14:32 through Semín, Kladruby, Tetov and Hlavečník to Bílé Vchynice; back at 15:07 through Tetov, Újezd u Přelouče and Komárov to Přelouč, autobusové nádraží (38 minutes). The real 14:25 starts at Jaselská and passes the railway station at 14:27. One bus.', leg(PRA, BV, '14:32', sp=17), leg(BV, PRA, '15:07', sp=18)),
 sim('621 Labské Chrčice', 120, 'Přelouč, autobusové nádraží 15:23 (the real 15:21 from the railway station) through Semín, Kladruby, Řečany, stará váha and Selmice to Labské Chrčice; back at 16:12 through Selmice and Kladruby to the bus station (26 minutes). One bus.', leg(PRA, LCH, '15:23', sp=19), leg(LCH, PRA, '16:12', sp=32), window=['15:15', '17:15']))
CUR = '622'; KA = 'Káranice, železniční stanice'
line(CUR, [PRA, 'Újezd u Přelouče', CHL],
 'Hourly Přelouč – Strašov – Újezd u Přelouče – Chlumec nad Cidlinou in the early afternoon, two buses in turn: Přelouč 12:40, 13:45 (13:40 from Jaselská), 14:46; Chlumec 12:40, 13:40, 14:40, 16:40. The bus that reaches Chlumec at 15:27 goes to Káranice at 15:37, back at 16:04, and leaves Chlumec at 16:40 for Přelouč. Later only short trips Přelouč – Újezd u Přelouče (15:46, 17:42).',
 sim('622', 480, 'One bus: Přelouč 12:40, 14:46 and Chlumec 13:40 through Vápno and Přepychy, then Káranice and back (15:37, 16:04) through Nové Město, Stará Voda and Chudeřice, and Chlumec 16:40 to Přelouč. All real minutes.',
     leg(PRA, CHL, '12:40', sp=9), leg(CHL, PRA, '13:40', sp=12), leg(PRA, CHL, '14:46', sp=13), leg(CHL, KA, '15:37'), leg(KA, CHL, '16:04'), leg(CHL, PRA, '16:40', sp=20), window=['12:35', '17:25']),
 sim('622 Jaselská', 480, 'The other bus: Chlumec 12:40 to Přelouč, Jaselská, Jaselská 13:40 through Semín to Chlumec, Chlumec 14:40 to Přelouč, then empty to Chlumec. All real minutes.',
     leg(CHL, PRJ, '12:40', sp=10), leg(PRJ, CHL, '13:40', sp=11), leg(CHL, PRA, '14:40', sp=14), empty(S(PRA), S(CHL), 35, 'empty, no stops on the way'), window=['12:35', '15:25']))
CUR = '623'; CHV, RE, PZ = 'Chvaletice, u parkoviště', 'Řečany nad Labem, křižovatka', 'Pardubice, Staré Čívice, Průmyslová zóna'
line(CUR, [PRZ, 'Zdechovice', CHV, RE, PZ],
 'Řečany – Chvaletice – Zdechovice – Přelouč, with shift trips on to the Pardubice, Staré Čívice industrial zone. One bus in the afternoon: Přelouč 12:00 to Řečany, Řečany 12:43 to Staré Čívice, Staré Čívice 14:12 through Kojice to Řečany, Řečany 15:30 to Přelouč, Přelouč 16:25 to Chvaletice. Chvaletice 18:52 to Přelouč. The 18:25 from Přelouč to Chvaletice and the Zdechovice shuttle at 14:24 (a 621 bus) are off the pattern.',
 sim('623', 480, 'The real 12:00, 12:43, 14:12, 15:30, 16:25 and 18:52, 23 to 73 minutes. At Chvaletice the bus waits until 18:52. One bus.',
     leg(PRZ, RE, '12:00', sp=8), leg(RE, PZ, '12:43', sp=9), leg(PZ, RE, '14:12', sp=10), leg(RE, PRZ, '15:30', sp=13),
     leg(PRZ, CHV, '16:25', sp=12), leg(CHV, PRZ, '18:52', sp=17), window=['12:00', '19:20']))
CUR = '625'; PO, SE, UR, LS = 'Podhořany u Ronova, Nový Dvůr', 'Semtěš, za křižovatkou', 'Urbanice', 'Lipoltice, stará hasičská zbrojnice'
line(CUR, [PRZ, PRA, 'Litošice', 'Sovolusky', PO],
 'Village loops south of Přelouč. One bus runs from the railway station at :25 every hour from 15:23: 15:23 to Podhořany and back at 15:52, 16:25 a loop through Jankovice, Litošice, Sovolusky, Lipoltice and Mokošín, 17:25 the same loop the other way through Podhořany and Semtěš, 18:25 to Podhořany. Other afternoon trips: 12:55 to Podhořany, 12:56 to Urbanice (back at 13:17), 14:10 from Jaselská to Semtěš (back at 14:40), 14:22 from Jaselská a long loop through Brloh, Podhořany and Sovolusky, 15:25 to Lipoltice (back at 15:42); and 624 to Brloh, Benešovice (13:50, back 13:57) and Valy (15:00, back 15:12). The bus from Semtěš reaches the bus station at 14:57 and leaves at 15:00 as 624; back at the railway station at 15:17, it leaves at 15:23 as 625 to Podhořany.',
 sim('625', 180, 'Podhořany and back (15:23, 15:52), the loop through Jankovice and Sovolusky (16:25, 44 minutes), the loop the other way through Podhořany and Semtěš (17:25, 53 minutes). All real minutes; the next round starts 18:23 (real 18:25). One bus.',
     leg(PRZ, PO, '15:23', sp=19), leg(PO, PRZ, '15:52', sp=28), leg(PRZ, PRZ, '16:25', sp=21), leg(PRZ, PRZ, '17:25', sp=20), window=['15:20', '18:20']),
 sim('625 + 624', 480, 'The other afternoon trips of 625 and 624 put together for one bus: Urbanice (12:56, 13:17), as 624 Brloh, Benešovice (13:50, 13:57), Semtěš (14:15 from the bus station, 14:40), as 624 Valy (15:00, 15:12), Lipoltice (15:25, 15:42). All real minutes. At Urbanice and Valy the bus turns in the same minute. The 12:55 to Podhořany and the 14:22 long loop are off the pattern; their stops are on these lines. One bus.',
     leg(PRZ, UR, '12:56', sp=12), leg(UR, PRA, '13:17', sp=9, lay=0), leg8('624', PRA, 'Brloh, Benešovice', '13:50'), leg8('624', 'Brloh, Benešovice', PRA, '13:57'),
     leg(PRA, SE, '14:15', sp=17), leg(SE, PRA, '14:40', sp=24), leg8('624', PRA, 'Valy, Veselská', '15:00'), leg8('624', 'Valy, Veselská', PRZ, '15:12', lay=0),
     leg(PRZ, LS, '15:25', sp=16), leg(LS, PRZ, '15:42', sp=27), window=['12:50', '16:00']))
CUR = '624'
line(CUR, [PRA, 'Valy, Veselská', 'Brloh, Benešovice'], 'On the card of 625: its afternoon trips are run between 625 trips.')
CUR = '627'; HMN, HMD, CHN = 'Heřmanův Městec, náměstí', 'Heřmanův Městec, nádraží', 'Choltice, náměstí'
line(CUR, [PRA, CHN, HMN],
 'One bus runs Přelouč – Choltice – Svinčany – Heřmanův Městec from 12:28 to 17:57: Přelouč 12:28, 14:26, 16:01, 17:30, Heřmanův Městec 13:00, 15:14, 17:02; later Heřmanův Městec 19:02 and Přelouč 19:30. In between, Přelouč 13:35 to Choltice, where the bus runs to Svojšice and back as 605 (13:51, 14:00) and returns at 14:07 to Přelouč. The 17:30 ends at Heřmanův Městec, nádraží at 17:57 and goes on at 18:02 as 650604 (Chrudimsko) to Pardubice.',
 sim('627 + 605 + 604', 480, 'The real sequence 12:28 to 18:34: Heřmanův Městec four times, through Jedousov or through Veselí, the Choltice – Svojšice trip as 605, and from Heřmanův Městec, nádraží at 18:02 as 650604 to Pardubice; then empty to Přelouč. 28 to 39 minutes a trip. One bus.',
     leg(PRA, HMN, '12:28', sp=15), leg(HMN, PRA, '13:00', sp=14), leg(PRA, CHN, '13:35', sp=17),
     leg8('605', CHN, 'Svojšice', '13:51', sp=25), leg8('605', 'Svojšice', CHN, '14:00', sp=2), leg(CHN, PRA, '14:07', sp=16),
     leg(PRA, HMN, '14:26', sp=19), leg(HMN, PRA, '15:14', sp=18), leg(PRA, HMN, '16:01', sp=21), leg(HMN, PRA, '17:02', sp=22),
     leg(PRA, HMD, '17:30', sp=25, lay=0), leg8('604', HMD, PA, '18:02', sp=30), empty(PA, S(PRA), 25, 'empty, no stops on the way'), window=['12:20', '18:40']))
CUR = '628'; SOP = 'Sopřeč, socha svatého Václava'
line(CUR, [PRA, SOP, RB],
 'Přelouč – Břehy – Sopřeč – Žáravice – Vyšehněvice – Rohovládova Bělá. One bus runs the afternoon: Přelouč 14:30, 15:20, 17:22, Rohovládova Bělá 14:56, 16:48 to Přelouč and 15:48, 18:05 to Sopřeč (back from Sopřeč at 16:07; the 18:05 ends at Sopřeč, where the first morning trip starts at 4:48). Earlier Přelouč 12:20 and Rohovládova Bělá 13:06.',
 sim('628', 180, 'Rohovládova Bělá 14:56 to Přelouč, 15:20 back, 15:48 to Sopřeč, 16:07 back, 16:48 to Přelouč, železniční stanice, 17:22 back. All real minutes; 17 to 29 minutes a trip. One bus.',
     leg(RB, PRA, '14:56', sp=8), leg(PRA, RB, '15:20', sp=7), leg(RB, SOP, '15:48', sp=10), leg(SOP, RB, '16:07', sp=9),
     leg(RB, PRZ, '16:48', sp=12), leg(PRZ, RB, '17:22', sp=11), window=['14:50', '17:50']))
# ------------------------------------------------------------------------------------------------ town line, coach
CUR = '655101'; PZS, LIP = 'Přelouč, železniční stanice', 'Přelouč, Lipiny'
line(CUR, [PZS, LIP],
 'One bus runs the town line all day. Each hour from 13:08: the railway station :08 through náměstí 17. listopadu, Pražská and Čáslavská to Lipiny, back at :25 (or :33) through Jihlavská and Kladenská škola, and at :54 a short round through the centre (Masarykovo and Pernštýnské náměstí). Some hours go to Štěpánov, hřbitov or Mělice instead (13:41, 15:39, 16:39; Mělice 12:48).',
 sim('MHD Přelouč', 60, 'Railway station :08 to Lipiny (14 minutes), Lipiny :25 back (14 minutes), railway station :54 round the centre (12 minutes); each leg as the 16:08, 16:25 and 14:54. One bus.',
     leg(PZS, LIP, 8, sp=27), leg(LIP, PZS, 25, sp=28), leg(PZS, PZS, 54, sp=51)))
CUR = '000174'; FL = 'Praha, ÚAN Florenc'
line(CUR, [PA, HK, FL],
 'Coach Praha – Hradec Králové – Pardubice – Poland – Ukraine, once a day each way; its stops in Czechia are Praha, Florenc and Černý Most, Hradec Králové and Pardubice. Pardubice 6:00 to Praha (8:30), Praha 8:30 to Pardubice (11:10), where it goes on abroad.',
 sim('000174', 480, 'The real 6:00 from Pardubice (150 minutes) and 8:30 from Praha (160 minutes); the afternoon repeats are 14:00 and 16:30. One coach.', leg(PA, FL, '6:00'), leg(FL, PA, '8:30', lay=0), window=['6:00', '11:30']))

c['lines'] = LINES
c['unmodelled'] = {
 '652': 'Run by the buses of 650651 Dašice – Luže – Skuteč, which go to Hostovice as 652 and back between their own trips (Dašice 14:01 / 14:05, 15:07 / 15:08, 15:29 / 15:30). It is modelled with 650651 on the Chrudimsko sheet.',
 '653': 'Two morning trips (Pardubice 6:50, Dašice 8:05); its stops are on 608 and 609, Kostěnice on 652.',
 '649': 'Two trips, none in the afternoon (Luže 6:18 to Dašice, Dašice 11:57 to Chroustovice), run by a 609 bus; every stop is on the Chrudimsko lines.',
 '000273': 'On 15 December this coach calls in Czechia only at Praha, Brno, Olomouc and Ostrava, Svinov; Pardubice is on its stop list but on no trip. It belongs to the sheet of its Czech end away from Praha.'}
c['coverage_exceptions'] = {
 'Kostěnice, obecní úřad': 'On 652, which is modelled with 650651 on the Chrudimsko sheet.',
 'Kostěnice, železniční stanice': 'On 652, which is modelled with 650651 on the Chrudimsko sheet.',
 'Dašice, Mrazírny': 'A Dašice stop on the 14:40 to Horní Jelení and the 16:27 from Dašice, which take another road through the town than the typed 609 trips; the other Dašice stops are on 609.',
 'Brno, ÚAN Zvonařka': 'Coach 000273, not modelled on this sheet.', 'Olomouc, autobusové nádraží': 'Coach 000273, not modelled on this sheet.'}
# the partner lines 650604 and 620782 belong to Chrudimsko: their stops that no line here runs are on its cards
for L_, nm_ in (('604', '650604'), ('782', '620782')):
    CUR = L_
    mine_ = {x for k, tr in T.items() if k not in ('604', '782') for t in tr for x in t['S']}
    for t in T[L_]:
        for x, tm in zip(t['S'], t['times']):
            if 780 <= tm < 1140 and x not in mine_ and x not in c['coverage_exceptions']:
                c['coverage_exceptions'][x] = f'On {nm_} of the Chrudimsko sheet.'
c['owner_checks'] = []
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable; no diversion is in force on 15 December.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

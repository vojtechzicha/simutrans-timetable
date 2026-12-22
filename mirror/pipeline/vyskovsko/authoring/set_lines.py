"""The line designs of the Vyškovsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 (18 Dec 2026, timetable of Tue 15 Dec 2026), the way of Svitavsko and Orlickoústecko, with the
joined-lines rule of 18 Dec 2026: every run-on of the IDS JMK vehicle blocks (GTFS block_id of 28 Sep 2026, used only where the 15 Dec trips are the
same) is one Simutrans line. The reasoning is in method-check-2026-12-18.md. Stop names are found by substring among the line's own stops, so a
renamed stop stops the run. Edit and rerun scripts/run.py.

Since 22 Dec 2026 a card is quick to type: plain lines there and back, two rows, one pair of ends each (kb/rules/bus-sheets.md, "Simplified cards"),
on an interval with the minutes bent (I) or every 480 with the real departures (N, X); no line is one bus's day typed trip by trip. The through joins stay. What each redesigned line types and leaves off: method-check-2026-12-22.md.
Thin places corrected (registers/JMK/2026-12-22/thin_audit.md; method-check-2026-12-22.md, last section): new lines 602 Rousínov and 631 Kobeřice, 156 every 45, two trips each way on 632 and 983,
640 by zdravotní středisko, 620 back by the railway station."""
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
    if sp:                                               # the stops and the running time of one real trip, fr to to
        t = trip(sp); i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
        k.setdefault('stops', t['S'][i:j + 1]); k.setdefault('rt', t['times'][j] - t['times'][i])
    if at is not None:
        d['at'] = at if isinstance(at, list) else [at]
        if k.pop('exact', False): k['only'] = list(d['at'])       # a typed real trip: the leg reads only the trips at its own minutes
    for x in ('via', 'notvia', 'stops_via'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if at is None and 'knot_at' not in k: k['untimed'] = True
    d.update(k); return d
def X(*a, **k):
    """a leg typed as exactly the real trips at its minutes (480-minute cycles)"""
    return leg(*a, exact=True, **k)
def leg8(L, *a, **k):
    """a leg run as another line: the bus changes number (its trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return leg(*a, lines=[L], **k)
    finally: CUR = me
def X8(L, *a, **k): return leg8(L, *a, exact=True, **k)
def N(*a, **k):
    """a row of a plain line there and back: the real departures, a turn of at least 2 minutes before it"""
    return X(*a, **{'lay': 2, **k})
def I(fr, to, at, sp=None, knot=None, core_to=None, kr=None, **k):
    """a row on a plain interval: the minute `at` at fr (or at the stop `knot`, the terminal leaving the running time of trip sp before)"""
    k.setdefault('lay', 2)
    if core_to: k['core_to'] = core_to
    if not knot: return leg(fr, to, at, sp=sp, **k)
    r = kr
    if r is None: t = trip(sp); r = t['times'][t['S'].index(S(knot))] - t['times'][t['S'].index(S(fr))]
    return leg(fr, to, sp=sp, knot=knot, knot_at=at if isinstance(at, list) else [at], knot_rt=r, **k)
def I8(L, *a, **k):
    """I for a row run as another line"""
    global CUR
    me, CUR = CUR, L
    try: return I(*a, lines=[L], **k)
    finally: CUR = me
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def empty(fr, to, rt, note='empty, no passengers'):
    """an empty run back to where the next real trip starts (untimed: the bus leaves on arrival)"""
    return dict(fr=C(fr), to=C(to), untimed=True, rt=rt, stops=[C(fr), C(to)], note=note)
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
def line(L, core, note, *sims, anchor=None, listed=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}), **({'listed': listed} if listed else {}))

VA, BR, RO = 'Vyškov, autobusové nádraží', 'Brno, ÚAN Zvonařka', 'Rousínov, autobusová stanice'
SA, SZ, SP = 'Slavkov u Brna, autobusová stanice', 'Slavkov u Brna, železniční stanice', 'Slavkov u Brna, poliklinika'
BA, BU = 'Bučovice, autobusová stanice', 'Bučovice, u školy'
NZ, SO = 'Nesovice, železniční stanice', 'Sokolnice, železniční stanice'
W480 = ['12:00', '19:30']; W8 = ['12:00', '20:00']

# ------------------------------------------------------------------------------------------------ Vyškov – Rousínov – Brno
CUR = '107'
line(CUR, [VA, RO, BR],
 'Vyškov – Rousínov – Brno. From Vyškov about every 30 minutes at :16 and :46 (12:46 – 19:16; there is no 13:16 and no 18:46, and an extra 14:31). From Brno every 15 minutes 13:34 – 16:04 '
 '(:04, :19, :34, :49; there is no 13:19), then every 20 (16:24 – 18:04), then 18:34 and 19:34. '
 '13:00 – 19:00, 19 buses leave Brno for Vyškov and 11 go back on 107 (4 more come by Luleč and run on as 107 from Rousínov, card of 730). '
 'Simplified: one plain line every 30; before 22 Dec it was one line every 480 with both ends twice in its schedule. '
 'Off the pattern: Brno 13:49, 14:19, 14:49, 15:49, 16:44, 17:44 (buses that stay at Vyškov). The Brno 15:19 is on the line 730 + 107 (card of 730).',
 sim('107', 30, 'Every 30, 3 buses: Vyškov :16 and :46 to Brno, Brno :02 and :32 back, 42 minutes each way. The real buses leave Vyškov at the same minutes and Brno mostly at :04 and :34.',
     I(VA, BR, '14:46', sp=39), I(BR, VA, '15:02', sp=40)))

CUR = '730'; RE = 'Rousínov, EDP'
line(CUR, [VA, 'Luleč, obecní úřad', 'Nemojany', RO, RE],
 'Vyškov – Drnovice – Luleč – Nemojany – Tučapy – Rousínov, about every 30 minutes each way. Some buses run on (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec): '
 'from Vyškov at 13:56, 14:30, 15:30 and 16:30 on from Rousínov as 107 to Brno (14:30, 15:00, 16:00, 17:00), and 602 from Brno at 14:21, 15:21 and 16:21 on from Rousínov as 730 to Vyškov '
 '(15:00, 16:00, 17:00). The other buses turn at Rousínov: they are the line 730. Rousínov, EDP has its own short round. '
 'Simplified: 730 is one plain line every 60, and the 13:56 that runs on is a line of its own; before 22 Dec they were one line every 480 with 13 rows.',
 sim('602 + 730 + 107', 480, 'Brno 14:21, 15:21, 16:21 as 602 to Rousínov, on as 730 by Luleč to Vyškov (15:27, 16:27, 17:27); Vyškov 14:30, 15:30, 16:30 as 730 by Luleč to Rousínov, on as 107 to Brno (15:23, 16:23, 17:23). '
     'Passengers stay on at Rousínov. At Brno the bus that came as 107 leaves as 602 an hour later.',
     X8('602', BR, RO, ['14:21', '15:21', '16:21'], notvia=['Komořany, obecní úřad'], note='on as 730'), X(RO, VA, ['15:00', '16:00', '17:00'], lay=1),
     X(VA, RO, ['14:30', '15:30', '16:30'], note='on as 107'), X8('107', RO, BR, ['15:00', '16:00', '17:00'], lay=1), window=['14:00', '17:30']),
 sim('730', 60, 'Every 60, 1 bus: Vyškov :00 by Luleč to Rousínov, Rousínov :30 back, 27 minutes each way. The real buses leave each end at :00 or :30, but for the 13:26 from Vyškov. '
     'The 18:30 from Rousínov is the bus that leaves Rousínov, EDP at 18:20 (typed as far as Rousínov on 730 EDP).',
     I(VA, RO, '15:00', sp=59), I(RO, VA, '15:30', sp=140)),
 sim('730 + 107', 480, 'Vyškov 13:56 as 730 by Luleč to Rousínov (14:27), on at 14:30 as 107 to Brno (14:53), passengers stay on; Brno 15:19 as 107 back to Vyškov (16:01). 1 bus.',
     X(VA, RO, '13:56', note='on as 107'), X8('107', RO, BR, '14:30', lay=1), X8('107', BR, VA, '15:19', lay=2), window=W8),
 sim('730 EDP', 480, 'Rousínov 14:35, 18:15 to Rousínov, EDP; EDP 14:45, 18:20 back. 4 minutes each way, 1 bus; at 18:19 it turns in 1 minute, as in the timetable. '
     'The real bus of the 18:20 goes on to Vyškov: from Rousínov it is the 18:30 of the line 730, so here everyone changes at Rousínov.',
     N(RO, RE, ['14:35', '18:15']), N(RE, RO, ['14:45', '18:20'], sp=84, lay=1), window=W8))

# ------------------------------------------------------------------------------------------------ Brno – Rousínov – Bučovice
CUR = '602'
line(CUR, [BR, 'Holubice, GLP Park', RO, 'Komořany, EDP', 'Dražovice', BA],
 'Brno – Holubice – Rousínov – Komořany – Letonice – Bučovice, hourly: Brno :51, Bučovice :02 (the 13:02 and 14:00 start at Bučovice, u školy; the 18:02 ends at Rousínov). '
 'The short buses Brno – Rousínov at 14:21, 15:21, 16:21 run on as 730 to Vyškov (card of 730). The 15:07 from Komořany is the 631 from Vyškov running on (card of 631). '
 'The short trips Bučovice 13:27 (from u školy) to Rousínov, Rousínov 14:01 to Bučovice and Bučovice 15:30 to Dražovice have their own line, 602 Rousínov. '
 'The 12:57 from Bučovice, u školy runs by Velešovice, u hřiště and Holubice, nadjezd; Holubice, nadjezd is on line 106 (Břeclavsko · Hodonínsko sheet), every hour each way. '
 'Approximate: the 18:02 from Bučovice really ends at Rousínov (the game bus goes on to Brno), and the 19:02 slot has no bus (next 20:07).',
 sim('602', 60, 'Brno – Holubice, GLP Park – Velešovice – Rousínov – Komořany – Podbřežice – Dražovice – Letonice – Bučovice, about 70 minutes each way.',
     leg(BR, BA, 51, via=['Komořany, obecní úřad']), leg(BA, BR, 2, core_to=RO, via=['Komořany, obecní úřad'])),
 sim('602 Rousínov', 480, 'Bučovice, autobusová stanice 13:32 and 15:30 – Letonice – Dražovice – Komořany – Rousínov, 28 minutes; back 14:01 and 20:59, 28 minutes. The bus turns at Rousínov at 14:01 in one minute, as the real one does. '
     'The 13:32 is the 13:27 from u školy; the real 15:30 goes by zdravotní středisko and ends at Dražovice. The 20:59 also runs at 12:59, when no real bus does. 1 bus.',
     X(BA, RO, ['13:32', '15:30'], sp=72, core_to='Dražovice', lay=2), X(RO, BA, ['14:01', '20:59'], sp=75, lay=1), window=W8), anchor='16:00')

# ------------------------------------------------------------------------------------------------ Kobeřice – Slavkov – Rousínov – Vyškov
CUR = '631'; KO = 'Kobeřice, pohostinství'
line(CUR, [VA, RO, 'Komořany, EDP', SA, 'Nížkovice', KO],
 'Vyškov – Rousínov – Slavkov – Heršpice – Nížkovice – Kobeřice, hourly: Vyškov :14, Slavkov towards Vyškov :13 (from Kobeřice at :48, in odd hours :43). '
 'Between Vyškov and Slavkov more buses run: Vyškov 14:44 (on to Kobeřice), poliklinika 12:37, 13:37 and 14:57 (to Rousínov); since 22 Dec they have a line of their own, every 120. Slavkov 13:47 to Nížkovice and the 14:44 from Vyškov on to Kobeřice (Slavkov 15:27) have their own line, 631 Kobeřice; the 14:03 back from Nížkovice is off the pattern. '
 'Two buses run on as another line (IDS JMK vehicle blocks): Vyškov 14:56 on from Komořany as 602 to Bučovice, and Kobeřice 14:53 (the bus of the 13:44 from Vyškov) on from Slavkov as 601 to Brno. '
 'Approximate: Kobeřice 17:48 has no bus (the 18:13 towards Vyškov starts at Slavkov), and the 19:14 from Vyškov is the 19:15 that ends at Slavkov.',
 sim('631', 60, 'Vyškov – Kobeřice, 63 minutes out; back read at Slavkov u Brna, autobusová stanice (:13), Kobeřice 25 minutes before.',
     leg(VA, KO, 14), leg(KO, VA, knot=SA, knot_at=[13])),
 sim('631 + 602', 480, 'Vyškov 14:56 as 631 to Komořany, EDP (11 minutes), on at once as 602 by Podbřežice and Letonice to Bučovice (15:30). Everyone gets off at Bučovice and the bus runs back to Vyškov empty.',
     X(VA, 'Komořany, EDP', '14:56', note='on as 602'), leg8('602', 'Komořany, EDP', BA, sp=27, note='on at once from Komořany'), empty(BA, VA, 30), window=W480),
 sim('631 + 601', 480, 'Vyškov 13:44 as 631 to Kobeřice (14:47); Kobeřice 14:53 to Slavkov (15:07), on as 601 at 15:13 to Brno (15:46); back as the next 601 from Brno, 16:21 to Slavkov, poliklinika, and empty to Vyškov.',
     X(VA, KO, '13:44'), X(KO, SA, '14:53', note='on as 601'), X8('601', SA, BR, '15:13'), X8('601', BR, SP, '16:21'), empty(SP, VA, 30), window=W480),
 sim('631 Slavkov', 120, 'Every 120, 1 bus: Vyškov 12:44, 14:44, 16:44, 18:44 by poliklinika to Slavkov, the bus station, 43 minutes; empty to poliklinika; poliklinika 13:37, 15:37, 17:37, 19:37 by the bus station back to Vyškov, 39 minutes. '
     'The real 14:44 runs on to Kobeřice; here everyone changes at Slavkov to 631 Kobeřice.',
     leg(VA, SA, '14:44', sp=16, only=['14:44'], lay=2), empty(SA, SP, 2), leg(SP, VA, '13:37', sp=57, core_to=RO, only=['12:37', '13:37', '14:57'], lay=2)),
 sim('631 Kobeřice', 480, 'Slavkov, autobusová stanice 13:51 and 15:29 – Nížkovice – Kobeřice, 20 minutes; back 6:18 and 19:38, 21 minutes. The 15:29 leaves 2 minutes after the real bus, so that people can change from 631 Slavkov. The real 13:51 starts at poliklinika at 13:47 and ends at Nížkovice. The 6:18 also runs at 14:18, when no real bus does. 1 bus.',
     leg(SA, KO, ['13:51', '15:29'], sp=20, core_to='Nížkovice', only=['13:51', '15:27'], lay=2), N(KO, SA, ['6:18', '19:38'], sp=31), window=W8))

# ------------------------------------------------------------------------------------------------ Slavkov – Brno, Slavkov – Bučovice, Slavkov – Křenovice
CUR = '601'
line(CUR, [SA, BR, SP],
 'Slavkov – Holubice – Brno, hourly: Slavkov :13 (18:43 in the evening), Brno :21 (13:11; some buses end at Slavkov, poliklinika). '
 'The 15:13 from Slavkov is the 631 from Kobeřice running on, and the 16:21 from Brno is how that bus comes back (card of 631). '
 'The 14:51 from Brno runs on from Slavkov as 632 to Bučovice. This line has the other trips.',
 sim('601', 480, 'Slavkov u Brna, autobusová stanice – Brno, ÚAN Zvonařka, 33 minutes each way; the real 12:13, 13:13, 14:13, 16:13, 17:13, 18:43 from Slavkov and 12:21, 13:11, 14:21, 15:21, 17:21, 18:21 from Brno.',
     X(SA, BR, ['12:13', '13:13', '14:13', '16:13', '17:13', '18:43']), X(BR, SA, ['12:21', '13:11', '14:21', '15:21', '17:21', '18:21'], core_to=SA), window=W480),
 sim('601 + 632', 480, 'Brno 14:51 as 601 to Slavkov (15:24), on at once as 632 to Bučovice (15:46). Everyone gets off at Bučovice and the bus runs back to Brno empty.',
     X(BR, SA, '14:51', note='on as 632'), leg8('632', SA, BA, sp=8, note='on at once from Slavkov'), empty(BA, BR, 45), window=W480))

CUR = '632'
line(CUR, [BA, SA], 'Bučovice – Křižanovice – Hodějice – Slavkov, a few trips a day. In the afternoon Bučovice 13:29 (from u školy, the bus station 13:34) and 14:29 to Slavkov, and straight back at 14:50. '
 'The 15:25 from Slavkov is the 601 from Brno running on (card of 601).',
 sim('632', 480, 'Bučovice, autobusová stanice 13:34 and 14:29 – Křižanovice – Hodějice – Slavkov, autobusová stanice, 21 minutes; back 13:57 and 14:52, 21 minutes. The real 14:50 turns in the same minute; here the bus waits 2 minutes. No real bus goes back at 13:57. 1 bus.',
     N(BA, SA, ['13:34', '14:29'], sp=3), leg(SA, BA, ['13:57', '14:52'], sp=6, skip=['15:25'], lay=2), window=W480))

CUR = '620'; KR = 'Křenovice, horní železniční stanice'; HO = 'Hodějice, točna'
line(CUR, [SA, SP, SZ, KR], 'Slavkov – Vážany nad Litavou – Hrušky – Křenovice, horní železniční stanice: Křenovice hourly at :40, Slavkov, autobusová stanice :36 (14:24 and 15:24 in between). '
 'Two buses run on as another line (IDS JMK vehicle blocks): the 630 from Hodějice at 14:10 goes on from Slavkov at 14:24 as 620, and the 620 from Křenovice at 18:40 goes on from Slavkov, železniční stanice as 630 to Hodějice. '
 'Each of them is a line of its own; the other trips are the line 620. '
 'Simplified: 620 is one plain line every 60; before 22 Dec its trips were part of the line 630 + 620, every 480 with 9 rows.',
 sim('630 + 620', 480, 'Hodějice 14:10 as 630 to Slavkov (14:22), on at 14:24 as 620 to Křenovice (14:40), passengers stay on; everyone off, empty back to Hodějice. 1 bus. The 14:40 from Křenovice is on the line 620.',
     leg8('630', HO, SA, '14:10', exact=True, sp=33, note='on as 620'), X(SA, KR, '14:24'), empty(KR, HO, 25), window=W480),
 sim('620 + 630', 480, 'Křenovice 16:40 to Slavkov, Slavkov 17:36 to Křenovice, Křenovice 18:40 to Slavkov, železniční stanice (18:55), on as 630 at 18:58 to Hodějice (19:25); empty back to Křenovice. 1 bus.',
     X(KR, SA, '16:40'), X(SA, KR, '17:36'), X(KR, SZ, '18:40', note='on as 630'), leg8('630', SZ, HO, '18:58', exact=True, sp=84), empty(HO, KR, 25), window=W480),
 sim('620', 60, 'Every 60, 1 bus: Slavkov, poliklinika :17 (the bus station :22) to Křenovice, 21 minutes; Křenovice :40 back by the railway station, 20 minutes, the road of the real 19:40. Every real trip from Křenovice leaves at :40; from the bus station the real ones leave at :24 or :36.',
     I(SP, KR, '15:22', knot=SA, sp=19), I(KR, SP, '15:40', sp=14, core_to=SA)))

# ------------------------------------------------------------------------------------------------ Hodějice – Slavkov – Otnice – Lovčičky
CUR = '630'; OT, LO, SR, HR = 'Otnice, hostinec u Marků', 'Lovčičky', 'Šaratice', 'Hostěrádky-Rešov'
line(CUR, [HO, 'Němčany, točna', SA, SZ, 'Křenovice, dolní železniční stanice', SR, OT, LO],
 'Hodějice – Němčany – Slavkov – Křenovice – Šaratice – Otnice – Lovčičky, hourly through Šaratice towards Lovčičky (:31, 12:31 – 17:31, 19:31) and Otnice towards Hodějice (:50; 12:50, 14:50 – 16:50, 18:50). '
 'Approximate at the ends: Hodějice is typed :47 (real 12:42, 13:37, 14:58, 15:47, 16:47; the 12:42 and 13:37 go round Slavkov, železniční stanice, the 14:58 skips Němčany), '
 'Hodějice 18:47 has no bus (the last real one is 17:58; the 19:31 at Šaratice starts at Slavkov, autobusová stanice 19:16), the 14:58 and 15:47 end at Otnice, Lovčičky 16:44 has no bus (it starts at Otnice 16:50), the 15:44 from Lovčičky is a separate trip to Otnice, and the 18:44 from Lovčičky ends at Slavkov, autobusová stanice; '
 'the game buses run the whole way. Slots with no bus: Šaratice 18:31, Hodějice 18:47, Otnice 13:50 and 17:50 (to check). '
 'Some buses run on as another line (IDS JMK vehicle blocks): Slavkov 13:56 and 14:56 on from Hostěrádky as 611 to Sokolnice, the 611 from Sokolnice at 14:56 and 15:56 on from Šaratice as 630 to Slavkov, '
 'Hodějice 14:10 on from Slavkov as 620 to Křenovice, and 620 from Křenovice 18:40 on from Slavkov, železniční stanice as 630 to Hodějice (both on the card of 620). '
 'Short trips Slavkov, železniční stanice – Němčany – Hodějice (12:58, 13:28, 13:56, 14:12, 14:30, 15:03, 17:58), Otnice – Lovčičky (17:44, 18:37), '
 'Křenovice – Šaratice (14:05, 14:16, 14:23) and Slavkov – Hostěrádky 15:56 (back 16:24) are off the pattern; their stops are on the lines.',
 sim('630', 60, 'Hodějice – Němčany – Slavkov – Šaratice – Otnice – Lovčičky straight through Slavkov (as the 16:47), 56 minutes; Hodějice 44 minutes before Šaratice. '
     'Back from Lovčičky 6 minutes before Otnice, through Slavkov, železniční stanice and Němčany, about 70 minutes.',
     leg(HO, LO, knot=SR, knot_at=[31], knot_rt=44, core_to=OT, sp=37), leg(LO, HO, knot=OT, knot_at=[50], core_to=SA)),
 sim('630 + 611', 480, 'Two rounds as the real buses run them: Slavkov 13:56 and 14:56 as 630 to Hostěrádky-Rešov, on as 611 to Sokolnice (14:31, 15:31); Sokolnice 14:56 and 15:56 as 611 to Šaratice, on at once as 630 to Slavkov (15:24, 16:24).',
     X(SA, HR, ['13:56', '14:56'], note='on as 611'), X8('611', HR, SO, ['14:22', '15:22']), X8('611', SO, SR, ['14:56', '15:56'], note='on as 630'),
     leg(SR, SA, sp=86, note='on at once from Šaratice'), window=W480))

# ------------------------------------------------------------------------------------------------ Sokolnice – Otnice / Dambořice
CUR = '611'; MI, OZ = 'Milešovice, hostinec Laštůvka', 'Otnice, zdravotní středisko'
line(CUR, [SO, HR, SR, MI, OZ],
 'Sokolnice – Újezd u Brna – Hostěrádky – Šaratice – Milešovice – Otnice, hourly: Sokolnice :26 (13:26 – 19:26), Milešovice towards Sokolnice :39 (12:39 – 19:39). '
 'Simplified: every bus runs to Otnice, zdravotní středisko and back; before 22 Dec this was one line every 480 with 13 rows. In the timetable only the 14:26 and 15:26 from Sokolnice go on to Otnice '
 'and only the 12:31, 13:31, 15:31 and 16:31 start there; the others turn at Milešovice, 8 minutes before. The 12:26 from Sokolnice has no real bus. '
 'The 14:26 is the bus of Brno line 73 (Areál Slatina 14:06 → Sokolnice 14:24, IDS JMK vehicle block); the Brno buses sheet types it too, as 73 + 611. '
 'Sokolnice 14:56 and 15:56 to Šaratice and Hostěrádky 14:22 and 15:22 to Sokolnice are buses of 630 (card of 630).',
 sim('611', 60, 'Sokolnice :26 by Milešovice to Otnice, zdravotní středisko, Otnice :31 back. 30 minutes each way, 2 buses.',
     leg(SO, OZ, 26, core_to=MI, lay=2), leg(OZ, SO, knot=MI, knot_at=[39], lay=2)), anchor='16:00')

CUR = '610'; DA, BO = 'Dambořice', 'Klobouky u Brna, Bohumilice'
line(CUR, [SO, OT, 'Bošovice, Plaňava', DA, LO],
 'Sokolnice – Újezd u Brna – Otnice – Bošovice – Velké Hostěrádky – Dambořice, hourly at :26 from both ends all day, and in the afternoon more buses at :56 (Sokolnice 13:56 – 18:56, Dambořice 14:56, 15:56, 17:56); '
 'eight afternoon trips run Sokolnice – Lovčičky. '
 'The 13:56 from Sokolnice is the bus of 151 from Brno, Jírova 13:15 running on (Sokolnice 13:50; IDS JMK vehicle block), and the same bus comes back from Dambořice at 14:56 (here 14:49): '
 'both trips are typed on the Brno-venkov sheet too, line 151 + 610. Brno city 73 Areál Slatina 15:21 → Sokolnice 15:47 runs on as 610 15:56 to Lovčičky (on the Brno buses sheet). '
 'Simplified: Dambořice every 30 and Lovčičky every 120; before 22 Dec it was every 60 with four more trips to Dambořice typed every 480.',
 sim('610', 30, 'Every 30, 3 buses: Sokolnice :26 and :56 to Dambořice, Dambořice :19 and :49 back, 35 minutes each way. The real buses leave Dambořice at :26 and :56.',
     I(SO, DA, '14:26', sp=21), I(DA, SO, '14:19', sp=30)),
 sim('610 Lovčičky', 120, 'Every 120, 1 bus: Sokolnice 12:26, 14:26, 16:26, 18:26 to Lovčičky, 17 minutes; Lovčičky 13:13, 15:13, 17:13, 19:13 back, 18 minutes. '
     'The real buses leave Sokolnice at 14:56, 15:30, 15:56 and 16:26, Lovčičky at 14:13, 15:13, 15:58 and 17:13.',
     I(SO, LO, '16:26', sp=29), I(LO, SO, '15:13', sp=26)), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Holubice – Pozořice
CUR = '720'
line(CUR, ['Pozořice, náměstí', 'Holubice, železniční stanice'], 'Holubice, železniční stanice – Holubice – Pozořice, hourly: Pozořice :28, Holubice :46. One bus. No bus runs between 8:46 and 13:28 (the game line runs all day).',
 sim('720', 60, 'Pozořice – Holubice, železniční stanice, 14 minutes each way.', leg('Pozořice, náměstí', 'Holubice, železniční stanice', 28), leg('Holubice, železniční stanice', 'Pozořice, náměstí', 46)))

# ------------------------------------------------------------------------------------------------ Rousínov town and Olšany
CUR = '731'; OL, VI, SL = 'Olšany', 'Rousínov, Vítovice', 'Rousínov, Slavíkovice'; KZ, CN = 'Rousínov, Kroužek', 'Rousínov, Čechyně, náves'
line(CUR, [RO, VI, SL, OL],
 'Rousínov – Vítovice, hourly 12:05 – 16:05 (back at :17), and Olšany – Habrovany – Rousínov, about hourly. Until 15:34 the Olšany buses run by Rousínov, škola, two of them on to Slavíkovice; from 16:35 the buses out of Rousínov '
 'go to Olšany by Vítovice and mostly come back straight. '
 'Simplified: three plain lines, one for each road; before 22 Dec these were two buses every 480 with 12 and 8 rows.',
 sim('731', 120, 'Every 120, 1 bus: Rousínov 12:35, 14:35, 16:35, 18:35 by Vítovice to Olšany, 20 minutes; Olšany 12:17, 14:17, 16:17, 18:17 straight back by Rousínov, škola, 10 minutes. With 731 Slavíkovice in the other hours Olšany has a bus every hour, as in the timetable.',
     I(RO, OL, '16:35', sp=76, via=[VI]), I(OL, RO, '16:17', sp=65)),
 sim('731 Vítovice', 60, 'Every 60, 1 bus: Rousínov :05 to Vítovice, Vítovice :17 back, 10 minutes each way, as the real buses until 16:17.',
     I(RO, VI, '15:05', sp=62, notvia=[OL]), I(VI, RO, '15:17', sp=67)),
 sim('731 Slavíkovice', 120, 'Every 120, 1 bus: Olšany 13:07, 15:07, 17:07, 19:07 by Rousínov, škola and the bus station to Slavíkovice, 15 minutes; Slavíkovice 13:34, 15:34, 17:34, 19:34 back (the bus station :40), 16 minutes. '
     'The real buses to Slavíkovice leave Olšany at 13:07 and 15:17, and the bus station back at 13:40 and 15:40.',
     I(OL, SL, '13:07', sp=15, core_to=RO), I(SL, OL, '13:40', knot=RO, sp=24, notvia=[VI])))

CUR = '732'
line(CUR, [RO, KZ, CN],
 'A small town line in Rousínov: the bus station – Rousínovec – Kroužek and the bus station – Čechyně, náves. Afternoon: 12:35 to Čechyně and back 12:40; 13:40 to Kroužek, 13:45 back through the bus station (13:50) to Čechyně, 13:55 back; '
 '15:45 to Kroužek and back 15:50. Kroužek, Rousínovec and Čechyně, náves have no other bus. '
 'Simplified: one line, to Kroužek and back and to Čechyně and back; before 22 Dec these were three lines with empty runs.',
 sim('732', 480, 'Bus station 13:40, 15:45 to Kroužek; Kroužek 13:45, 15:50 back to the bus station; bus station 12:35, 13:50 to Čechyně, náves; Čechyně 12:40, 13:55 back to the bus station. 5 minutes each. '
     'The 13:45 from Kroužek runs through the bus station to Čechyně, passengers stay on. 3 buses (two lines, one to each end, need 4); the timetable turns the bus at Kroužek and Čechyně in the same minute.',
     N(RO, KZ, ['13:40', '15:45']), N(KZ, RO, ['13:45', '15:50']), N(RO, CN, ['12:35', '13:50'], lay=0), N(CN, RO, ['12:40', '13:55']), window=W8))

# ------------------------------------------------------------------------------------------------ lines from Vyškov
CUR = '750'; OP, NS, DK, RY = 'Vyškov, Opatovice, náves', 'Nové Sady', 'Vyškov, Dědice, kasárna', 'Vyškov, Rychtářov, točna'
line(CUR, [VA, DK, OP, RY, 'Studnice', NS],
 'Vyškov – Dědice, every 20 to 30 minutes, and on to Opatovice, to Rychtářov or by Rychtářov and Studnice to Nové Sady (five operators share the line). '
 'Simplified: three plain lines, together as many buses through Dědice as in the timetable; before 22 Dec Opatovice and Nové Sady were one line every 480 with 18 rows. '
 'The short trips to Dědice, kasárna have no slots of their own: their road is on all three lines. '
 'Dědice, kasárna 16:25 to Vyškov is the 756 from Podivice running on (card of 756).',
 sim('750', 90, 'Every 90, 1 bus: Vyškov 12:20, 13:50, 15:20, 16:50, 18:20, 19:50 by Dědice, Rychtářov and Studnice to Nové Sady; Nové Sady 13:04, 14:34, 16:04, 17:34, 19:04 back. 42 minutes each way. '
     'The real buses leave Vyškov at 13:30, 14:55, 15:50 (to Studnice), 16:50 and 18:20, Nové Sady at 12:33, 14:18, 15:44 and 17:33.',
     I(VA, NS, '16:50', sp=177, core_to='Studnice'), I(NS, VA, '17:34', sp=58)),
 sim('750 Opatovice', 60, 'Every 60, 1 bus: Vyškov :10 to Opatovice, 18 minutes; Opatovice :53 back, 15 minutes. The real buses leave Vyškov at :10, :30 and :50, Opatovice mostly at :55.',
     I(VA, OP, '14:10', sp=167), I(OP, VA, '15:53', sp=12)),
 sim('750 Rychtářov', 120, 'Every 120, 1 bus: Vyškov 12:30, 14:30, 16:30, 18:30 round Opatovice to Rychtářov, točna, 32 minutes; Rychtářov 13:15, 15:15, 17:15, 19:15 straight back, 24 minutes. '
     'The real buses to Rychtářov leave at 12:50 (straight) and 14:30, back at 13:16 and 15:15.',
     I(VA, RY, '14:30', sp=11), I(RY, VA, '15:15', sp=30)))

CUR = '756'; PO, RA = 'Podivice', 'Radslavice, Radslavičky'
line(CUR, [VA, 'Pustiměř, náves', RA, PO, DK],
 'Vyškov – Pustiměř – Radslavice – Podivice, about hourly, some trips only to Radslavičky. '
 'One bus runs on as 750 (IDS JMK vehicle block): Podivice 15:57 round Radslavice and sídliště V. Nejedlého to Dědice, kasárna (16:25), on as 750 to Vyškov (16:35). In the evening one bus runs Podivice – Dědice, kasárna and back. '
 'Simplified: Vyškov – Podivice is one plain line every 120; before 22 Dec these were two buses every 480 with 8 and 7 rows.',
 sim('756', 120, 'Every 120, 1 bus: Vyškov 12:07, 14:07, 16:07, 18:07 by Radslavice to Podivice, 41 minutes; Podivice 13:04, 15:04, 17:04, 19:04 back by Radslavice, 40 minutes. '
     'The real buses leave Vyškov at 13:07, 14:07, 15:02 and 16:17, Podivice at 13:04, 13:51 and 19:29 and Radslavičky at 14:35.',
     I(VA, PO, '14:07', sp=15, core_to=RA), I(PO, VA, '13:20', knot=RA, sp=18, core_to='Pustiměř, náves')),
 sim('756 + 750', 480, 'Vyškov 15:17 as 756 straight to Podivice (15:50); Podivice 15:57 by Radslavice to Dědice, kasárna (16:25), on at once as 750 to Vyškov (16:35), passengers stay on. 1 bus.',
     X(VA, PO, '15:17'), X(PO, DK, '15:57', note='on as 750'), leg8('750', DK, VA, sp=150, note='on at once from Dědice'), window=W480),
 sim('756 Dědice', 480, 'Podivice 18:04 by Radslavice to Dědice, kasárna; Dědice 18:32 back. 26 minutes each way, 1 bus.',
     N(PO, DK, '18:04'), N(DK, PO, '18:32'), window=W8))

CUR = '957'; PZ, ZE = 'Pustiměř, ZŠ', 'Želeč'
line(CUR, [VA, PZ, 'Drysice', ZE], 'Vyškov – Pustiměř – Drysice – Želeč (– Prostějov in the morning). Afternoon: Vyškov 14:32 to Pustiměř, ZŠ; Pustiměř, ZŠ 16:35 to Želeč; evening Vyškov 20:17 to Želeč and back 20:47. '
 'Drysice and Želeč are also on 957 of the Prostějovsko page, every hour at :45 from Prostějov and :47 from Vyškov.',
 sim('957', 480, 'One bus, its real trips: Vyškov 14:32 to Pustiměř, ZŠ (18 minutes), Pustiměř 16:35 to Drysice and Želeč (12 minutes), Želeč 20:47 back to Vyškov (27 minutes). The cycle repeats the 20:47 at 12:47, when no bus runs.',
     X(VA, PZ, '14:32'), X(PZ, ZE, '16:35'), X(ZE, VA, '20:47'), window=['14:00', '21:00']))

CUR = '751'; LY = 'Lysovice, obecní úřad'
line(CUR, [VA, LY], 'Vyškov – Rostěnice-Zvonovice – Lysovice, five trips each way: Vyškov 12:05, 14:05, 15:05, 16:35, 18:35, Lysovice 13:05, 14:35, 15:35, 16:55, 19:35. '
 'Simplified: one plain line every 60; before 22 Dec it was every 480 with four trips each way.',
 sim('751', 60, 'Every 60, 1 bus: Vyškov :05 to Lysovice, Lysovice :35 back, 20 minutes each way.', I(VA, LY, '15:05', sp=101), I(LY, VA, '15:35', sp=102)))

CUR = '752'; VZ = 'Vážany'
line(CUR, [VA, 'Topolany', 'Prusy-Boškůvky, Boškůvky', VZ], 'Vyškov – Topolany – Moravské Prusy – Boškůvky – Vážany: Vyškov 12:11, 14:08, 14:41, 15:11, 16:36, 18:26, Vážany 13:02, 14:43, 15:09, 15:43, 17:13. '
 'Simplified: one plain line every 60; before 22 Dec it was every 480 with five trips each way.',
 sim('752', 60, 'Every 60, 1 bus: Vyškov :11 through Boškůvky to Vážany, Vážany :41 back through Boškůvky, 28 minutes each way. In the afternoon only the 13:02 back calls at Boškůvky in the timetable.',
     I(VA, VZ, '15:11', sp=17), I(VZ, VA, '15:41', sp=16)))

CUR = '753'; PA, DT, MO, ME = 'Pačlavice', 'Dětkovice', 'Morkovice-Slížany, Morkovice, náměstí', 'Medlovice, rozcestí 1.0'; IV = 'Ivanovice na Hané, autobusová stanice'
line(CUR, [VA, ME, 'Švábenice', DT, PA, MO, IV],
 'Vyškov – Rybníček – Medlovice – Švábenice – Dětkovice – Pačlavice – Morkovice, about hourly; most trips turn at Pačlavice, two at Dětkovice, and short trips run Ivanovice – Švábenice – Pačlavice. '
 'One bus runs on as 754 (IDS JMK vehicle block): Vyškov 15:04 to Medlovice, rozcestí (15:25), on as 754 to Orlovice (15:34). '
 'Simplified: Vyškov – Morkovice every 60 and Ivanovice – Pačlavice every 120; before 22 Dec this was one line every 480 with 11 rows.',
 sim('753', 60, 'Every 60, 2 buses: Vyškov :21 to Morkovice, Morkovice :28 back (Pačlavice :34), 36 minutes each way. '
     'The real buses leave Vyškov at uneven minutes between 12:11 and 18:21 and mostly turn at Pačlavice, 6 minutes before Morkovice.',
     I(VA, MO, '15:21', sp=25, core_to=DT), I(MO, VA, '16:37', knot=DT, sp=28)),
 sim('753 + 754', 480, 'Vyškov 15:04 as 753 to Medlovice, rozcestí (15:25), on at once as 754 to Moravské Málkovice and Orlovice (15:34), passengers stay on; everyone off, empty back to Vyškov. 1 bus.',
     X(VA, ME, '15:04', note='on as 754'), leg8('754', ME, 'Orlovice', sp=501, note='on at once from Medlovice'), empty('Orlovice', VA, 30), window=W480),
 sim('753 Ivanovice', 120, 'Every 120, 1 bus: Ivanovice 12:21, 14:21, 16:21, 18:21 by Švábenice to Pačlavice; Pačlavice 12:04, 14:04, 16:04, 18:04 back. 15 minutes each way. '
     'The real buses leave Ivanovice at 13:46 and 18:21, Dětkovice at 13:57 and 14:37 and Pačlavice at 18:04.',
     I(IV, PA, '18:21', sp=31, core_to=DT), I(PA, IV, '18:07', knot=DT, sp=32)))

CUR = '754'; ORL, IV = 'Orlovice', 'Ivanovice na Hané, autobusová stanice'
line(CUR, [IV, ME, ORL, VA], 'Ivanovice na Hané – Medlovice – Moravské Málkovice – Orlovice: Ivanovice 12:21, 14:21, 14:51, 15:31, 16:26, 17:31, 18:31, Orlovice 13:00, 14:50, 15:30, 17:05, 17:30, 19:10. '
 'Once a day the bus runs Vyškov 13:18 – Orlovice (round Ivanovice, Chvalkovice na Hané) and Orlovice 14:20 – Vyškov. '
 'Medlovice, rozcestí 15:25 to Orlovice is the 753 from Vyškov running on (card of 753). Orlovice 15:45 to Moravské Málkovice is off the pattern. '
 'Simplified: Ivanovice – Orlovice is one plain line every 60. Every bus from Orlovice goes round by Chvalkovice na Hané, as the real 15:30 does: with the 13:18 from Vyškov the village has more buses than its two real ones.',
 sim('754', 60, 'Every 60, 1 bus: Ivanovice :31 to Orlovice, 19 minutes; Orlovice :55 back to Ivanovice, 19 minutes, and on round by Chvalkovice na Hané, 7 minutes more.',
     I(IV, ORL, '15:31', sp=9), I(ORL, IV, '16:55', stops=trip(14)['S'] + trip(10)['S'][trip(10)['S'].index(IV) + 1:], rt=26)),
 sim('754 Vyškov', 480, 'Vyškov 13:18 through Ivanovice and Chvalkovice na Hané to Orlovice (52 minutes), Orlovice 14:20 back to Vyškov (38 minutes). One bus.',
     X(VA, ORL, '13:18'), X(ORL, VA, '14:20'), window=W480))

CUR = '983'
line(CUR, [VA, MO], 'Vyškov – Heroltice – Rybníček – Švábenice – Dětkovice – Pačlavice – Morkovice (licence of Zlínský kraj; named "– Brno", but no trip runs beyond Vyškov). '
 'Afternoon: Vyškov 13:35 and 16:50, Morkovice 14:44. Morkovice is also on 280 of the Kroměřížsko page, every 40 minutes, and on 934 of the Prostějovsko page, every hour and a half.',
 sim('983', 480, 'Vyškov 13:35 and 16:50 – Morkovice, 28 minutes; back 14:44 and 17:58, 29 minutes. No real bus goes back at 17:58. 1 bus.', X(VA, MO, ['13:35', '16:50']), leg(MO, VA, ['14:44', '17:58'], sp=3, lay=2), window=W480))

CUR = '156'; BD = 'Bohdalice-Pavlovice, Bohdalice'
line(CUR, [VA, BD, BA], 'Vyškov – Hlubočany – Kučerov – Bohdalice – Kozlany – Bučovice: Vyškov hourly at :05 (12:05 – 17:05) and 18:35, Bučovice hourly at :06 (12:06 – 17:06) and 19:08, and three more buses from Bohdalice to Vyškov (14:05, 14:58, 16:58). '
 'Simplified: every 45 minutes, all the way. Vyškov 14:35 to Bohdalice runs on as 166 to Brankovice (card of 166).',
 sim('156', 45, 'Every 45: Vyškov 12:05, 12:50, 13:35, 14:20, 15:05, 15:50, 16:35, 17:20, 18:05, 18:50 and 19:35 to Bučovice, 41 minutes; Bučovice 12:03, 12:48, 13:33, 14:18, 15:03, 15:48, 16:33, 17:18, 18:03, 18:48 and 19:33 back, 44 minutes. 2 buses.',
     I(VA, BA, '12:05', sp=105), I(BA, VA, '12:03', sp=10), window=W8))

CUR = '166'; BK, BZ, BM = 'Brankovice, škola', 'Brankovice, železniční stanice', 'Brankovice, motorest'; OU = 'Brankovice, obecní úřad'
line(CUR, [VA, BD, 'Hvězdlice, Nové Hvězdlice', BK, BZ, BM],
 'Vyškov – Pavlovice – Bohdalice – Hvězdlice – Chvalkovice – Nemochovice – Brankovice: Vyškov 13:02, 16:02 and 18:32 to Brankovice, Brankovice 12:31, 14:03 and 16:59 back, and short trips Vyškov – Bohdalice (14:32, 15:02, 16:37) and Bohdalice 17:28 to Brankovice. '
 'One bus runs on (IDS JMK vehicle block): 156 from Vyškov at 14:35 goes on from Bohdalice as 166 to Brankovice, železniční stanice (15:25), back 15:27 to Bohdalice and 15:58 to Vyškov. '
 'Simplified: 166 is one plain line every 60; before 22 Dec it was every 480 with two of these trips each way.',
 sim('166', 60, 'Every 60, 2 buses: Vyškov :37 by Pavlovice and Brankovice, škola to Brankovice, železniční stanice, 55 minutes; železniční stanice :34 back (škola :38), 53 minutes. '
     'In the timetable the 13:02 and the 14:03 turn at škola, the 16:02 and the 16:59 at železniční stanice, the 12:31 and the 18:32 at motorest.',
     I(VA, BZ, '13:37', core_to=BD, stops=trip(3)['S'] + [BZ], rt=55), I(BZ, VA, '14:39', knot=OU, kr=5, core_to=BD, stops=[BZ] + trip(6)['S'], rt=53)),
 sim('156 + 166', 480, 'Vyškov 14:35 as 156 to Bohdalice (22 minutes), on at once as 166 by Kozlany, Hvězdlice and Nemochovice to Brankovice, železniční stanice (15:25); back 15:27 to Bohdalice and 15:58 by Pavlovice to Vyškov (16:22).',
     X8('156', VA, BD, '14:35', note='on as 166'), leg(BD, BZ, sp=107, note='on at once from Bohdalice'), X(BZ, BD, '15:27'), X(BD, VA, '15:58'), window=W480))

CUR = '167'; BL = 'Blansko, autobusové stanoviště'
line(CUR, [VA, 'Senetářov, MŠ', 'Krásensko', BL], 'Vyškov – Drnovice – Ruprechtov – Podomí – Senetářov – Jedovnice – Blansko: Vyškov 12:45, 13:45, 14:45, 15:45, Blansko 13:37, 14:37, 15:13, 16:15, 17:13, '
 'and short trips Vyškov – Senetářov (12:05, 17:05, 18:30; back 12:41, 19:21) and Vyškov – Krásensko (14:25, back 14:55). '
 'Simplified: one plain line every 60, and every bus runs to Blansko; before 22 Dec it was every 480 with four trips each way.',
 sim('167', 60, 'Every 60, 3 buses: Vyškov :45 to Blansko, 65 minutes; Blansko :13 back, 60 minutes.',
     I(VA, BL, '14:45', sp=28, core_to='Krásensko'), I(BL, VA, '15:47', knot='Krásensko', sp=29)))

# ------------------------------------------------------------------------------------------------ lines from Bučovice and Nesovice
CUR = '640'; RS, KZS = 'Rašovice, škola', 'Křižanovice, železniční stanice'
line(CUR, [BA, KZS, RS], 'Bučovice – Marefy – Křižanovice – Rašovice: Bučovice 12:19, 13:36 (from u školy), 14:29, 16:21, 17:51, Rašovice 12:45, 14:00, 15:50, 17:20, '
 'and short trips Rašovice – Křižanovice, železniční stanice (Rašovice 14:50, 15:20, 16:50, 18:50; back 15:12, 15:37, 17:02, 19:00). '
 'Simplified: one plain line every 60, and every bus runs the whole way; before 22 Dec it was every 480 with four trips each way.',
 sim('640', 60, 'Every 60, 1 bus: Bučovice :21 by zdravotní středisko to Rašovice, 21 minutes; Rašovice :50 back the same way, 22 minutes.',
     I(BA, RS, '16:32', knot=KZS, sp=11, kr=11), I(RS, BA, '15:50', sp=16, core_to=KZS)))

CUR = '641'; MR = 'Mouřínov'
line(CUR, [BA, MR], 'Bučovice – Mouřínov: Bučovice 12:30 and 14:05 (from u školy), 15:20, 16:10, 18:10, Mouřínov 12:48, 14:38, 15:38, 16:38, 18:38. '
 'Simplified: one plain line every 60; before 22 Dec it was every 480 with four trips each way.',
 sim('641', 60, 'Every 60, 1 bus: Bučovice :10 to Mouřínov, 13 minutes; Mouřínov :38 back, 12 minutes.', I(BA, MR, '16:10', sp=17), I(MR, BA, '15:38', sp=16)))

CUR = '644'; KS = 'Kojátky, Šardičky'
line(CUR, [BA, 'Bučovice, Černčín', KS], 'Bučovice – Černčín – Kojátky, one bus: Bučovice 13:38, 14:38, 16:08, 18:08, Kojátky 12:32, 14:02, 15:02, 16:32.',
 sim('644', 480, 'Bučovice – Kojátky, Šardičky, about 20 minutes; the real trips.', X(BA, KS, ['13:38', '14:38', '16:08', '18:08']), X(KS, BA, ['12:32', '14:02', '15:02', '16:32']), window=W480))

CUR = '643'; HV, CH, NV = 'Hvězdlice, Nové Hvězdlice', 'Chvalkovice', 'Nevojice, točna'
line(CUR, [BA, BU, NV, NZ, HV, CH, BK], 'Bučovice – Nesovice – Uhřice – Hvězdlice – Chvalkovice – Nemochovice – Brankovice, school-day trips about hourly, some only part of the way. '
 'Simplified: one plain line every 60, and every bus runs to Brankovice; before 22 Dec these were two buses every 480 with 8 and 6 rows.',
 sim('643', 60, 'Every 60, 2 buses: Bučovice, u školy :01 (the bus station :06) by Hvězdlice and Brankovice, motorest to Brankovice, škola, 56 minutes; Brankovice, škola :05 back (Nesovice :35), 49 minutes. '
     'The real buses leave the bus station at :06 (from u školy the 12:30 goes only to Nevojice, točna and the 13:25 only to Nesovice) and Brankovice at 13:05 and 15:00; the others back start on the way. Only the real 18:06 calls at Brankovice, motorest.',
     I(BU, BK, '14:06', knot=BA, sp=7, core_to=NV, rt=56, stops=[y for x in trip(7)['S'] for y in (([BM] if x == BK else []) + [x])]),
     I(BK, BU, '13:35', knot=NZ, sp=50, core_to=NV)))

CUR = '650'; KN, KV, NM, NZS = 'Koryčany, náměstí', 'Koryčany, závod', 'Nemotice', 'Nemotice, železniční stanice'
line(CUR, [BD, NZ, NZS, NM, KN, KV], 'Bohdalice – Milonice – Nesovice – Nemotice – Mouchnice – Koryčany, school-day trips, many only between Koryčany and Nesovice. '
 'One bus comes from Brankovice as 651 and runs on at Nesovice (IDS JMK vehicle block): Brankovice, škola 13:05 → Nesovice 13:19 → 650 at 13:22 to Koryčany, závod (13:44). That bus is the line 651 + 650 here. '
 'Simplified: Bohdalice – Koryčany and Nesovice – Koryčany, each one plain line every 120, one after the other every hour; before 22 Dec the trips were two lines every 480 with 8 rows each, 3 buses.',
 sim('651 + 650', 480, 'Brankovice, škola 13:05 as 651 to Nesovice, on as 650 at 13:22 to Koryčany, závod (13:44), passengers stay on; Koryčany, závod 14:17 to Bohdalice (14:55), then empty to Brankovice. 1 bus.',
     X8('651', BK, NZ, '13:05', note='on as 650'), X(NZ, KV, '13:22'), X(KV, BD, '14:17'), empty(BD, BK, 25), window=W480),
 sim('650', 120, 'Every 120, 1 bus: Bohdalice 12:56, 14:56, 16:56, 18:56 to Koryčany, 45 minutes; Koryčany 12:00, 14:00, 16:00, 18:00 back, 44 minutes. '
     'The real buses leave Bohdalice at 14:56 and 16:56, Koryčany at 13:20 and 14:17 and Nesovice for Bohdalice at 16:39.',
     I(BD, KN, '16:56', sp=81), I(KN, BD, '16:00', sp=78, core_to=NZ)),
 sim('650 Nesovice', 120, 'Every 120, 1 bus: Nesovice 12:22, 14:22, 16:22, 18:22 to Koryčany; Koryčany 13:20, 15:20, 17:20, 19:20 back. 19 minutes each way. '
     'The real buses leave Nesovice at 14:22 (to Nemotice) and 16:22 and Nemotice at 18:31, Koryčany at 12:00, 16:00, 17:20 and 18:20 (to Nemotice).',
     I(NZ, KN, '16:22', sp=13, core_to=NM), I(KN, NZ, '17:20', sp=82, core_to=NZS)))

CUR = '651'; KT, ST = 'Kožušice, točna', 'Střílky, náměstí'
line(CUR, [NZ, 'Dobročkovice', BK, KT, ST], 'Nesovice – Dobročkovice – Brankovice – Malínky – Kožušice, with trips to Střílky and short trips to Brankovice, school-day trips. '
 'Brankovice, škola 13:05 to Nesovice runs on as 650 (card of 650). '
 'Simplified: Kožušice is one plain line every 60, and the short trips to Dobročkovice and Brankovice count on it; before 22 Dec this was one bus every 480 with 8 rows.',
 sim('651', 60, 'Every 60, 1 bus: Nesovice :19 by Brankovice, škola to Kožušice, 24 minutes; Kožušice :55 straight back, 19 minutes. The real buses leave Nesovice at 15:29, 17:19 and 19:19, Kožušice at 15:55, 18:05 and 20:00.',
     I(NZ, KT, '17:19', sp=87, core_to='Dobročkovice'), I(KT, NZ, '15:55', sp=96)),
 sim('651 Střílky', 480, 'Nesovice 13:49 by Brankovice, škola to Střílky (28 minutes); Střílky 14:57 back by škola (27); Nesovice 16:24 to Střílky without škola (25), everyone off, empty back. 1 bus.',
     N(NZ, ST, '13:49', sp=85), N(ST, NZ, '14:57', sp=94), N(NZ, ST, '16:24', sp=89), empty(ST, NZ, 25), window=W8))

# ------------------------------------------------------------------------------------------------ Vyškov town lines
CUR = '741'; PK, FR, PU, RG = 'Vyškov, poliklinika', 'Vyškov, Fritzmeier', 'Vyškov, Pustiměřská', 'Vyškov, Remagg'
WHERE = 'Lines 741 and 742 are the two halves of one round: 741 from poliklinika through the bus station, Palánek and Tyršova to the factories (Remagg, Fritzmeier, Pustiměřská), 742 back through Na vyhlídce and Agrodům. '
line(CUR, [PK, VA, RG, FR, PU], WHERE + 'Hourly in the morning, about every 30 to 60 minutes in the afternoon. '
 'Simplified: one plain line every 60, out as 741 and back as 742, and two short lines for the real trips to and from Pustiměřská around 14:00; before 22 Dec these were two buses every 480 with 8 and 7 rows.',
 sim('741 + 742', 60, 'Every 60, 1 bus: poliklinika :10 as 741 by the bus station and Tyršova to Fritzmeier, 26 minutes; Fritzmeier :40 as 742 by Na vyhlídce and Agrodům back to poliklinika, 27 minutes. Everyone changes at both ends. '
     'Joined 1 bus, 741 and 742 apart 2, each running back empty (3 and 6 with the two lines to Pustiměřská). In the afternoon the real buses leave poliklinika at :10, :15, :20 or :40 and Fritzmeier at :10 or :40.',
     I(PK, FR, '12:10', sp=19, core_to=RG), I8('742', FR, PK, '12:43', knot=RG, sp=27)),
 sim('741 + 742 Pustiměřská', 480, 'Poliklinika 13:15 as 741 by the bus station, Palánek and Tyršova to Pustiměřská (28 minutes); Pustiměřská 14:12 as 742 straight back by the bus station to poliklinika (19). Everyone changes at Pustiměřská. 1 bus.',
     N(PK, PU, '13:15', sp=21), X8('742', PU, PK, '14:12', sp=41, lay=2), window=W8),
 sim('741 + 742 autobusové nádraží', 480, 'The bus station 13:40 as 741 straight to Pustiměřská (12 minutes); Pustiměřská 14:25 as 742 by Na vyhlídce and Agrodům to poliklinika (29), everyone changes at Pustiměřská; then empty to the bus station. 1 bus.',
     N(VA, PU, '13:40', sp=41), X8('742', PU, PK, '14:25', sp=25, lay=2), empty(PK, VA, 5), window=W8))
CUR = '742'; line(CUR, [PU, FR, RG, VA, PK], WHERE + 'It is on the card of 741.')

CUR = '743'
line(CUR, [VA, PK], 'The bus station – Palánek – Tyršova – Joklova – sídliště Osvobození – poliklinika and back, every 50 to 60 minutes: the bus station 12:24, 13:14, 14:04, 14:54, 15:44, 16:24, 17:24, 18:24, '
 'poliklinika 12:50, 13:40, 14:30, 15:20, 16:10, 16:50. '
 'Simplified: one plain line every 60; before 22 Dec it was every 480 with five trips each way.',
 sim('743', 60, 'Every 60, 1 bus: the bus station :24 to poliklinika, 22 minutes; poliklinika :50 back, 20 minutes.', I(VA, PK, '16:24', sp=25), I(PK, VA, '16:50', sp=28)))

CUR = '744'; NV2, DK2, VT = 'Vyškov, Na vyhlídce', 'Vyškov, Dědice, kasárna', 'Vyškov, VTÚPV'
line(CUR, [NV2, DK2, FR, VT], 'Na vyhlídce – Tyršova – Dědice, kasárna, with one trip each way to Fritzmeier around 14:00 and one to VTÚPV. VTÚPV has no other bus. '
 'Simplified: two short rounds with the real minutes; before 22 Dec this was one bus every 480 with 8 rows.',
 sim('744', 480, 'Na vyhlídce 13:00 to Dědice, kasárna (16 minutes); Dědice 13:25 to Fritzmeier (21); Fritzmeier 14:10 to Dědice (22); Dědice 14:35 to Na vyhlídce (17). 1 bus.',
     N(NV2, DK2, '13:00'), N(DK2, FR, '13:25'), N(FR, DK2, '14:10'), N(DK2, NV2, '14:35'), window=W8),
 sim('744 VTÚPV', 480, 'Na vyhlídce 15:05 by the bus station and Dědice to VTÚPV (22 minutes); VTÚPV 15:30 to Na vyhlídce (20); Na vyhlídce 15:50 to Dědice, kasárna (16); Dědice 16:10 to Na vyhlídce (17). 1 bus; at 15:50 it turns in the same minute, as in the timetable.',
     N(NV2, VT, '15:05'), N(VT, NV2, '15:30'), N(NV2, DK2, '15:50', lay=0), N(DK2, NV2, '16:10'), window=W8))

c['lines'] = LINES
c['unmodelled'] = {}
CUR = '602'
c['coverage_exceptions'] = {S('Holubice, nadjezd'): 'On line 106 (Břeclavsko · Hodonínsko sheet), every hour each way.'}
CUR = '610'
c['coverage_exceptions'][S('Klobouky u Brna, Bohumilice')] = 'On line 541 (Břeclavsko · Hodonínsko sheet).'
c['owner_checks'] = [
 ['730', '730 every 60 (Vyškov :00, Rousínov :30), 1 bus. Eight of its 13 real trips are exact; Vyškov 12:30, 13:26 and 17:30 and Rousínov 13:00 and 14:00 are 26 to 30 minutes from a slot. Vyškov 13:56 (730 + 107) and 14:00 (730) pass Drnovice in the same minute and run together from there.',
  'the real departures, every 480: 2 buses.'],
 ['620', '620 every 60 (Slavkov, poliklinika :17, Křenovice :40), 1 bus. From Křenovice every real trip is exact; from Slavkov the 12:36, 13:36, 16:36 and 18:36 leave 14 minutes earlier. '
  'At Křenovice 16:40 and 18:40 a second bus leaves too, on 620 + 630, and at Slavkov 14:24 the 630 + 620 2 minutes after it.',
  'the real minutes at both ends (Slavkov, poliklinika :31, Křenovice :40): 2 buses.'],
 ['611', '611 every 60 to Otnice, zdravotní středisko, 2 buses. The 12:26 from Sokolnice has no real bus. Of the real trips, five of seven from Sokolnice end at Milešovice and four of eight back start there. '
  'The 14:26 is typed on the Brno buses sheet too (73 + 611), so two buses leave Sokolnice then.',
  'the real trips without the 14:26, every 480 with 13 rows: the same 2 buses.'],
 ['731', '731 is three plain lines, 3 buses (2 before). Every real trip has a bus within 10 minutes (the 17:35 and the 19:35 from Rousínov go at 17:40 and 19:40 by škola, not by Vítovice). From Rousínov, škola to Olšany there is no bus near the real 12:42 and 14:37, only at 13:42 and 15:42. The 18:07 from Olšany really goes by Vítovice; here every bus from Olšany goes straight.',
  'Olšany – Slavíkovice every 60 and Rousínov – Vítovice every 30: 2 buses, but no bus from Vítovice to Olšany.'],
 ['750', '750 is three plain lines, 3 buses (2 before): through Dědice 18 buses each way 12:00 – 20:00, as many as in the timetable, up to 31 minutes from the real ones. The short trips to Dědice, kasárna have no slots of their own. '
  'Two real buses to Nové Sady go round Opatovice; here everyone changes at Dědice.',
  'the real departures, every 480, one line to each end: 8 buses.'],
 ['756', '756 every 120 (Vyškov 14:07, Podivice 13:04), 1 bus, with the bus that runs on as 750 and the evening pair to Dědice exact: 3 buses (2 before). The 13:07, 13:51, 14:35 and 15:02 are 45 to 60 minutes from a slot on their own road, the 19:29 25 minutes.',
  'the real departures, every 480: 5 buses.'],
 ['753', '753 every 60 (Vyškov :21, Morkovice :28), 2 buses, and Ivanovice – Pačlavice every 120, 1 bus; with the bus that runs on as 754 4 buses (2 before). The real trips are up to 35 minutes from a slot. Only the 15:21 out and the 16:28 back really run beyond Pačlavice.',
  'the real departures, every 480: 7 buses.'],
 ['643', '643 every 60 (Bučovice, u školy :01, Brankovice :05), all the way, 2 buses as before. Five of the 15 real trips are 15 to 29 minutes from a slot: Nesovice 12:20, Bučovice 12:30 and 13:25, Chvalkovice 15:50 and Hvězdlice 16:55.',
  'the real departures, every 480: 6 buses.'],
 ['650', '650 is two plain lines every 120, 2 buses; with the bus that comes as 651 3 buses. Eleven of the 14 real trips are within 3 minutes of a slot. The 13:20 from Koryčany ends at Nesovice (Bohdalice by the 14:00), the 16:39 from Nesovice leaves 15 minutes earlier (16:24) and the 18:20 from Koryčany 20 minutes earlier. At Nesovice 13:22 two buses leave for Koryčany, this line and 651 + 650.',
  'the real departures, every 480: 5 buses.'],
 ['651', '651 every 60 (Nesovice :19, Kožušice :55), 1 bus, and Střílky as it really runs, 1 bus: 2 buses (1 before). The 12:29 to Dobročkovice, 15:29, 18:05 and 20:00 are 5 to 10 minutes from a slot; the short trips Dobročkovice 12:38 and Brankovice, škola 14:03 have no slot of their own (the bus from Kožušice passes Brankovice, křižovatka at :02). At 16:36 the bus to Kožušice and the 16:24 to Střílky pass Brankovice, křižovatka together.',
  'the short trips on a line of their own, every 480: 4 buses.'],
 ['741', '741 + 742 every 60 (poliklinika :10, Fritzmeier :40), 1 bus, and the four trips to and from Pustiměřská around 14:00 as they really run, two lines with 1 bus each (2 buses in all before). Poliklinika 14:40 and 15:40 and Fritzmeier 15:10, 16:10 and 17:10 are 30 minutes from a slot.',
  'the main line with its real departures too, every 480: 3 buses instead of 1.'],
 ['107', '107 every 30, 3 buses (5 before). From Vyškov the real trips are exact but for the 14:31; from Brno the game leaves 2 minutes before the real :04 and :34. Six afternoon buses from Brno (13:49, 14:19, 14:49, 15:49, 16:44, 17:44) are extra ones that stay at Vyškov.',
  'the real :04 and :34 from Brno: 4 buses.'],
 ['166', '166 every 60 (Vyškov :37, Brankovice, železniční stanice :34), 2 buses. The 16:37 is exact, the 14:32 and 18:32 are 5 minutes off, its other trips from or to Vyškov 25 minutes or less. The other way: Vyškov :02 has five exact trips, but then 166 leaves with 643 between Hvězdlice and Brankovice all day, and that road has a bus every hour instead of every half hour. Three real trips out end at Bohdalice; here every bus runs to Brankovice, železniční stanice. Brankovice, motorest is on 643.',
  'every 120 at the same minutes: 1 bus, but four buses each way, two fewer than the timetable from Vyškov to Bohdalice.'],
 ['167', '167 every 60, all the way to Blansko, 3 buses as before. The 12:45 to 15:45 from Vyškov are exact, the other real trips up to 24 minutes off; four of eight out and three of eight back really turn at Krásensko or Senetářov.',
  'the real Blansko trips only, every 480: the same 3 buses, half the departures.'],
 ['610', '610 to Dambořice every 30, 3 buses, and to Lovčičky every 120, 1 bus: 4 buses (3 before). From Sokolnice every trip to Dambořice is exact, from Dambořice the game leaves 7 minutes before the real :26 and :56. Sokolnice 13:56 and Dambořice 14:56 (here 14:49) are typed on the Brno-venkov sheet too (151 + 610), Sokolnice 15:56 on the Brno buses sheet (73 + 610).',
  'the real :26 and :56 from Dambořice: 5 buses. Without the Lovčičky line 1 bus less; 630 calls at Lovčičky every hour.'],
 ['640', '640 every 60, the whole way, 1 bus (2 before). The real trips are up to 30 minutes from a slot; all buses go by zdravotní středisko, really only the 12:19 and 14:29 out and the 12:45 back do; the short trips Rašovice – Křižanovice are slots of the same line.',
  'the real trips Bučovice – Rašovice only, every 480: 2 buses, half the departures.'],
 ['641', '641 every 60, 1 bus as before. All real trips but the 12:30 from Bučovice, u školy are within 10 minutes of a slot; the 12:30 and the 14:05 start at u školy, 5 minutes before the bus station.',
  'the real 14:10, 15:20, 16:10 and 18:10, every 480: the same 1 bus, one trip each way fewer.'],
 ['743', '743 every 60, 1 bus (2 before). Six of the 14 real trips are exact, the others up to 30 minutes off: the real bus comes every 50 minutes in the afternoon.',
  'the real minutes 13:14 to 16:50, every 480: 2 buses, three trips out and one back fewer.'],
 ['751', '751 every 60, 1 bus (2 before). Six of the 10 real trips are exact; Vyškov 16:35 and 18:35 and Lysovice 13:05 and 16:55 are 20 to 30 minutes from a slot.',
  'four of the real trips each way, every 480: 2 buses.'],
 ['752', '752 every 60 (Vyškov :11, Vážany :41), both ways through Boškůvky, 1 bus (3 before). Five of the 11 real trips are within 3 minutes of a slot, the others up to 30 minutes off.',
  'five of the real trips each way, every 480: 3 buses.'],
 ['631', '631 Slavkov every 120, 1 bus: with it 631 between Vyškov and Slavkov runs as often as the timetable: Vyškov 14:44 and Slavkov, poliklinika 13:37 are exact, the 12:37 and the 14:57 are 60 and 40 minutes from a slot; the real 14:44 runs on to Kobeřice, here everyone changes at Slavkov to 631 Kobeřice (15:29). '
  '631 Kobeřice, 1 bus: Slavkov 13:51 and Kobeřice 6:18 and 19:38 are exact, Slavkov 15:29 is 2 minutes after the real bus, the 14:18 has no real bus.',
  'without the two: 2 buses less, and fewer buses than the timetable both ways.'],
 ['602', '602 Rousínov, 1 bus: Bučovice 13:32 and 15:30 and Rousínov 14:01 are exact; no real bus leaves Rousínov at 12:59, and the 15:30 really ends at Dražovice.', 'without it: 1 bus less, and one bus fewer than the timetable both ways between Rousínov and Bučovice.'],
 ['632', 'Bučovice 13:34 and 14:29 are exact, the 14:50 back leaves at 14:52, 1 bus. No real bus leaves Slavkov at 13:57.', 'the 14:50 to the minute, 2 buses.'],
 ['983', 'Vyškov 13:35 and 16:50 and Morkovice 14:44 are exact, 1 bus. No real bus leaves Morkovice at 17:58.', 'without the 16:50, the same 1 bus.'],
 ['754', '754 every 60, 1 bus (2 before), with 754 Vyškov as it really runs. The 15:31, 17:31 and 18:31 from Ivanovice are exact, the Orlovice :55 is 5 minutes from the real 13:00 and 14:50, the other real trips are up to 25 minutes off.',
  'six of the real trips each way, every 480: 2 buses.'],
 ['630', '630 every 60 has slots with no bus: Šaratice 18:31 towards Lovčičky (Hodějice 17:47), Hodějice 18:47 (the 19:31 at Šaratice starts at Slavkov), Otnice 13:50 and 17:50 towards Hodějice (Lovčičky 13:44, 17:44).',
  'type the real through buses only (5 + 5 at Šaratice and Otnice on a 480 cycle): 4 buses, as many as the every-60 line needs with 2 minutes at Lovčičky.'],
 ['156', 'Every 45, 2 buses, eleven trips each way for the eight real ones from Vyškov and the ten to Vyškov: exact at Vyškov 12:05 and 15:05, 3 minutes early at Bučovice 12:06 and 15:06, the others up to 20 minutes off. The bus has only 2 and 3 minutes at the ends. At Vyškov 13:35, 16:35 and 19:35 it leaves 2 minutes before 166.',
  'every 60 at the real :05 and :06, and the 14:05, 14:58 and 16:58 from Bohdalice on a line of their own, 3 buses.'],
 ['Bučovice, u školy', 'Between 12:30 and 15:01 eleven real buses start at the school (602, 632, 640, 641 and 643); here only 643 does, every hour, and the others start at the bus station, 5 minutes on.', '641 from the school too, the same 1 bus, but then every trip starts there.'],
 ['Vyškov, Tyršova', 'Around 14:00 three real buses (752 14:08, 753 13:54 and 14:09) go by Palánek and Tyršova. Here 752 and 753 always go by Tržiště, as all their other trips do, and only the 754 13:18 leaves the town by Tyršova.',
  '752 by Palánek and Tyršova, the same 1 bus: then none of its trips goes the way of the other five real ones.'],
 ['one bus short', 'On these roads one bus fewer runs between 12:00 and 20:00 than in reality: 630 between Slavkov, poliklinika and Hodějice and between Křenovice and Šaratice, 640 Křižanovice – Rašovice, 651 Brankovice, škola – Nesovice (the 14:03).', 'a line of its own for each road, at least 1 more bus each.']]
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable.']]
# Card texts after the 2-minute turns (19 Dec 2026): the bus counts and the same-minute turns the cards named
TXT2 = {
 ('602', '602'): [('', ' Four buses: at Bučovice the bus waits at least 2 minutes (the timetable turns it in 1 minute).')],
 ('630', '630'): [('', ' Four buses: at Lovčičky the bus waits at least 2 minutes (the timetable turns it in 1 minute).')],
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
 ('602', '602', 1, 'Bučovice, autobusová stanice'),
 ('630', '630', 1, 'Lovčičky'),
]
for L_, sn_, i_, fr_ in TURN2:
    g_ = next(x for x in LINES[L_]['sim'] if x['name'] == sn_)['legs'][i_]
    assert g_['fr'] == fr_ and not g_.get('untimed'), (L_, sn_, i_, g_['fr'])
    g_['lay'] = 2
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)     # no version history on the page (kb/rules/sheet-wording.md)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

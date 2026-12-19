"""The line designs of the Vyškovsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 (18 Dec 2026, timetable of Tue 15 Dec 2026), the way of Svitavsko and Orlickoústecko, with the
joined-lines rule of 18 Dec 2026: every run-on of the IDS JMK vehicle blocks (GTFS block_id of 28 Sep 2026, used only where the 15 Dec trips are the
same) is one Simutrans line. The reasoning is in method-check-2026-12-18.md. Stop names are found by substring among the line's own stops, so a
renamed stop stops the run. Edit and rerun scripts/run.py.

Lines with no repeating minute in the afternoon are typed as their real trips on one 480-minute cycle (each slot a real trip; Step 8: a one-bus
sequence becomes a circuit on a period that holds it), so no slot of the afternoon is a trip that does not run."""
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
W480 = ['12:00', '19:30']

# ------------------------------------------------------------------------------------------------ Vyškov – Rousínov – Brno
CUR = '107'
line(CUR, [VA, RO, BR],
 'Vyškov – Rousínov – Brno. From Vyškov about every 30 minutes at :16 and :46 (12:46 – 19:16; there is no 13:16 and no 18:46, and an extra 14:31). From Brno every 15 minutes 13:34 – 16:04 '
 '(:04, :19, :34, :49; there is no 13:19), then every 20 (16:24 – 18:04), then 18:34 and 19:34. '
 '13:00 – 19:00, 19 buses leave Brno for Vyškov and 11 go back on 107 (4 more come by Luleč and run on as 107 from Rousínov, card of 730). '
 'Typed: Vyškov :46 with Brno :04 and Vyškov :16 with Brno :34 (16:24 and 17:24 in the 20-minute hours). '
 'Off the pattern: Vyškov 14:31 and Brno 13:49, 14:19, 14:49, 15:19, 15:49, 16:44, 17:44, 19:34 (buses that stay at Vyškov).',
 sim('107', 480, 'One line with both ends twice in its schedule: Vyškov 12:46, 13:46, 14:46, 15:46, 16:46, 17:46 to Brno, back from Brno 13:04, 14:04, 15:04, 16:04, 17:04, 18:04; '
     'Vyškov 14:16, 15:16, 16:16, 17:16, 18:16, 19:16 to Brno, back 13:34, 14:34, 15:34, 16:24, 17:24, 18:34. 42 minutes each way.',
     X(VA, BR, ['12:46', '13:46', '14:46', '15:46', '16:46', '17:46']), X(BR, VA, ['13:04', '14:04', '15:04', '16:04', '17:04', '18:04']),
     X(VA, BR, ['14:16', '15:16', '16:16', '17:16', '18:16', '19:16']), X(BR, VA, ['13:34', '14:34', '15:34', '16:24', '17:24', '18:34']), window=['12:30', '19:30']))

CUR = '730'; RE = 'Rousínov, EDP'
line(CUR, [VA, 'Luleč, obecní úřad', 'Nemojany', RO, RE],
 'Vyškov – Drnovice – Luleč – Nemojany – Tučapy – Rousínov, about every 30 minutes each way. Some buses run on (IDS JMK vehicle blocks of 28 Sep 2026, the same trips on 15 Dec): '
 'from Vyškov at 13:56, 14:30, 15:30 and 16:30 on from Rousínov as 107 to Brno (14:30, 15:00, 16:00, 17:00), and 602 from Brno at 14:21, 15:21 and 16:21 on from Rousínov as 730 to Vyškov '
 '(15:00, 16:00, 17:00). Rousínov, EDP has its own short round.',
 sim('602 + 730 + 107', 480, 'Brno 14:21, 15:21, 16:21 as 602 to Rousínov, on as 730 by Luleč to Vyškov (15:27, 16:27, 17:27); Vyškov 14:30, 15:30, 16:30 as 730 by Luleč to Rousínov, on as 107 to Brno (15:23, 16:23, 17:23). '
     'Passengers stay on at Rousínov. At Brno the bus that came as 107 leaves as 602 an hour later.',
     X8('602', BR, RO, ['14:21', '15:21', '16:21'], notvia=['Komořany, obecní úřad'], note='on as 730'), X(RO, VA, ['15:00', '16:00', '17:00'], lay=1),
     X(VA, RO, ['14:30', '15:30', '16:30'], note='on as 107'), X8('107', RO, BR, ['15:00', '16:00', '17:00'], lay=1), window=['14:00', '17:30']),
 sim('730 + 107', 480, 'The other two 730 buses, as they run. First: Rousínov 13:00 to Vyškov; Vyškov 13:56 by Luleč to Rousínov, on as 107 to Brno (14:53), everyone off, empty back to Vyškov; '
     'Vyškov 17:00, Rousínov 17:30, Vyškov 18:00, Rousínov 18:30 (from Rousínov, EDP at 18:20). Second: Vyškov 13:26, Rousínov 14:00, Vyškov 15:00, Rousínov 15:30, Vyškov 17:30.',
     X(RO, VA, '13:00'), X(VA, RO, '13:56', note='on as 107'), X8('107', RO, BR, '14:30', lay=1), empty(BR, VA, 40), X(VA, RO, '17:00'), X(RO, VA, '17:30'), X(VA, RO, '18:00'), X(RO, VA, '18:30'),
     X(VA, RO, '13:26'), X(RO, VA, '14:00'), X(VA, RO, '15:00'), X(RO, VA, '15:30'), X(VA, RO, '17:30'), window=W480),
 sim('730 EDP', 480, 'Rousínov – Rousínov, EDP and back: 14:35 out, 14:45 back. The 18:15 out goes on from EDP to Vyškov at 18:20 (on the line 730 at 18:30).',
     X(RO, RE, '14:35'), X(RE, RO, '14:45'), window=W480))

# ------------------------------------------------------------------------------------------------ Brno – Rousínov – Bučovice
CUR = '602'
line(CUR, [BR, 'Holubice, GLP Park', RO, 'Komořany, EDP', 'Dražovice', BA],
 'Brno – Holubice – Rousínov – Komořany – Letonice – Bučovice, hourly: Brno :51, Bučovice :02 (the 13:02 and 14:00 start at Bučovice, u školy; the 18:02 ends at Rousínov). '
 'The short buses Brno – Rousínov at 14:21, 15:21, 16:21 run on as 730 to Vyškov (card of 730). The 15:07 from Komořany is the 631 from Vyškov running on (card of 631). '
 'Short trips Rousínov – Bučovice (12:29, 14:01), Bučovice – Rousínov (13:27) and Bučovice – Dražovice (15:30) are off the pattern; their stops are on the line. '
 'The 12:57 from Bučovice, u školy runs by Velešovice, u hřiště and Holubice, nadjezd; Holubice, nadjezd is on line 106 (Břeclavsko · Hodonínsko sheet), 18 buses 13:00 – 19:00. '
 'Approximate: the 18:02 from Bučovice really ends at Rousínov (the game bus goes on to Brno), and the 19:02 slot has no bus (next 20:07).',
 sim('602', 60, 'Brno – Holubice, GLP Park – Velešovice – Rousínov – Komořany – Podbřežice – Dražovice – Letonice – Bučovice, about 70 minutes each way.',
     leg(BR, BA, 51, via=['Komořany, obecní úřad']), leg(BA, BR, 2, core_to=RO, via=['Komořany, obecní úřad'])), anchor='16:00')

# ------------------------------------------------------------------------------------------------ Kobeřice – Slavkov – Rousínov – Vyškov
CUR = '631'; KO = 'Kobeřice, pohostinství'
line(CUR, [VA, RO, 'Komořany, EDP', SA, 'Nížkovice', KO],
 'Vyškov – Rousínov – Slavkov – Heršpice – Nížkovice – Kobeřice, hourly: Vyškov :14, Slavkov towards Vyškov :13 (from Kobeřice at :48, in odd hours :43). '
 'The 14:44 from Vyškov (at Kobeřice 13:00 – 19:00 eight buses arrive from Vyškov, five leave for Vyškov and one for Slavkov) and the short trips around Slavkov (13:37, 13:47, 14:03, 14:57) are off the pattern; their stops are on the line. '
 'Two buses run on as another line (IDS JMK vehicle blocks): Vyškov 14:56 on from Komořany as 602 to Bučovice, and Kobeřice 14:53 (the bus of the 13:44 from Vyškov) on from Slavkov as 601 to Brno. '
 'Approximate: Kobeřice 17:48 has no bus (the 18:13 towards Vyškov starts at Slavkov), and the 19:14 from Vyškov is the 19:15 that ends at Slavkov.',
 sim('631', 60, 'Vyškov – Kobeřice, 63 minutes out; back read at Slavkov u Brna, autobusová stanice (:13), Kobeřice 25 minutes before.',
     leg(VA, KO, 14), leg(KO, VA, knot=SA, knot_at=[13])),
 sim('631 + 602', 480, 'Vyškov 14:56 as 631 to Komořany, EDP (11 minutes), on at once as 602 by Podbřežice and Letonice to Bučovice (15:30). Everyone gets off at Bučovice and the bus runs back to Vyškov empty.',
     X(VA, 'Komořany, EDP', '14:56', note='on as 602'), leg8('602', 'Komořany, EDP', BA, sp=27, note='on at once from Komořany'), empty(BA, VA, 30), window=W480),
 sim('631 + 601', 480, 'Vyškov 13:44 as 631 to Kobeřice (14:47); Kobeřice 14:53 to Slavkov (15:07), on as 601 at 15:13 to Brno (15:46); back as the next 601 from Brno, 16:21 to Slavkov, poliklinika, and empty to Vyškov.',
     X(VA, KO, '13:44'), X(KO, SA, '14:53', note='on as 601'), X8('601', SA, BR, '15:13'), X8('601', BR, SP, '16:21'), empty(SP, VA, 30), window=W480))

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
line(CUR, [BA, SA], 'Bučovice – Křižanovice – Hodějice – Slavkov, a few trips a day. In the afternoon one bus Bučovice 14:29 – Slavkov 14:50 and straight back at 14:50. '
 'The 15:25 from Slavkov is the 601 from Brno running on (card of 601). The 13:29 from Bučovice, u školy is off the pattern; its stops are on the line.',
 sim('632', 480, 'Bučovice – Slavkov, 21 minutes; the bus turns at Slavkov in the same minute, as in the timetable.', X(BA, SA, '14:29'), X(SA, BA, '14:50', lay=0), window=W480))

CUR = '620'; KR = 'Křenovice, horní železniční stanice'; HO = 'Hodějice, točna'
line(CUR, [SA, SZ, KR], 'Slavkov – Vážany nad Litavou – Hrušky – Křenovice, horní železniční stanice: Křenovice hourly at :40, Slavkov at :24 until 15:24, then :36; two buses after 16:00. '
 'Both buses run on as 630 (IDS JMK vehicle blocks): the 630 from Hodějice at 14:10 goes on from Slavkov at 14:24 as 620 and stays on 620 for the afternoon, and the second bus goes from Křenovice at 18:40 '
 'to Slavkov, železniční stanice and on as 630 to Hodějice. Each bus is one Simutrans line. Slavkov, poliklinika 13:31 and Křenovice 13:40 are off the pattern; their stops are on the line.',
 sim('630 + 620', 480, 'The first bus: Hodějice 14:10 as 630 to Slavkov (14:22), on as 620 at 14:24 to Křenovice; then 620 Křenovice 14:40, Slavkov 15:24, Křenovice 15:40, Slavkov 16:36, Křenovice 17:40, Slavkov 18:36; empty back to Hodějice. '
     'At Křenovice it turns in the same minute at 14:40 and 15:40, as in the timetable.',
     leg8('630', HO, SA, '14:10', exact=True, sp=33, note='on as 620'), X(SA, KR, '14:24'), X(KR, SA, '14:40', lay=0), X(SA, KR, '15:24'), X(KR, SA, '15:40', lay=0),
     X(SA, KR, '16:36'), X(KR, SA, '17:40'), X(SA, KR, '18:36'), empty(KR, HO, 25), window=W480),
 sim('620 + 630', 480, 'The second bus: Křenovice 16:40 to Slavkov, Slavkov 17:36 to Křenovice, Křenovice 18:40 to Slavkov, železniční stanice (18:55), on as 630 at 18:58 to Hodějice (19:25); empty back to Křenovice.',
     X(KR, SA, '16:40'), X(SA, KR, '17:36'), X(KR, SZ, '18:40', note='on as 630'), leg8('630', SZ, HO, '18:58', exact=True, sp=84), empty(HO, KR, 25), window=W480))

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
 'Sokolnice – Újezd u Brna – Hostěrádky – Šaratice – Milešovice (– Otnice), hourly: Sokolnice :26, Milešovice towards Sokolnice :39. Most buses turn at Milešovice, hostinec Laštůvka; '
 'Sokolnice 14:26 and 15:26 go on to Otnice, zdravotní středisko, and Otnice 13:31, 15:31, 16:31 start there. '
 'The 14:26 is the bus of Brno line 73 (Areál Slatina 14:06 → Sokolnice 14:24, IDS JMK vehicle block; on the Brno buses sheet). The 13:31 from Otnice is off the pattern. '
 'Sokolnice 14:56 and 15:56 to Šaratice and Hostěrádky 14:22 and 15:22 to Sokolnice are buses of 630 (card of 630).',
 sim('611', 480, 'Two buses, their real trips. First: Sokolnice 13:26 to Milešovice, back 14:39; 15:26 to Otnice, back 16:31; 17:26 to Milešovice, back 18:39; 19:26 to Milešovice, then empty to Otnice (8 minutes). '
     'Second: Otnice 15:31; Sokolnice 16:26 to Milešovice, back 17:39; 18:26 to Milešovice, back 19:39. Sokolnice – Milešovice 22 minutes, on to Otnice 8 more.',
     X(SO, MI, '13:26'), X(MI, SO, '14:39'), X(SO, OZ, '15:26'), X(OZ, SO, '16:31'), X(SO, MI, '17:26'), X(MI, SO, '18:39'), X(SO, MI, '19:26'), empty(MI, OZ, 8),
     X(OZ, SO, '15:31'), X(SO, MI, '16:26'), X(MI, SO, '17:39'), X(SO, MI, '18:26'), X(MI, SO, '19:39'), window=['13:00', '20:00']))

CUR = '610'; DA, BO = 'Dambořice', 'Klobouky u Brna, Bohumilice'
line(CUR, [SO, OT, 'Bošovice, Plaňava', DA, LO],
 'Sokolnice – Újezd u Brna – Otnice – Bošovice – Velké Hostěrádky – Dambořice, hourly at :26 from both ends all day, and in the afternoon buses at :56 '
 '(Sokolnice 13:56, 14:56, 16:56, Dambořice 14:56, 15:56, 17:56). Off the pattern: Sokolnice 15:56 (by Bohumilice), 17:56, 18:56. '
 'The 13:56 from Sokolnice is the bus of 151 from Brno, Jírova 13:15 running on (Sokolnice 13:50; IDS JMK vehicle block), and the same bus comes back from Dambořice at 14:56: '
 'both trips are typed on the Brno-venkov sheet, line 151 + 610 (the 151 part has more stops). Brno city 73 Areál Slatina 15:21 → Sokolnice 15:47 runs on as 610 15:56 to Lovčičky (on the Brno buses sheet). '
 'The short trips Sokolnice – Lovčičky (14:56, 15:30, 16:26; back 14:13, 15:13, 15:58, 17:13) are off the pattern; Lovčičky is on 630.',
 sim('610', 60, 'Sokolnice – Dambořice, 35 minutes each way.', leg(SO, DA, 26, notvia=[BO], skip=['13:56', '14:56', '16:56']), leg(DA, SO, 26, notvia=[BO], skip=['14:56', '15:56', '17:56'])),
 sim('610 :56', 480, 'Sokolnice 14:56 and 16:56 to Dambořice, 35 minutes the direct road (the 16:56 goes round Klobouky u Brna, Bohumilice), Dambořice 15:56 and 17:56 back. Sokolnice 13:56 and Dambořice 14:56 are on the Brno-venkov sheet (151 + 610).',
     X(SO, DA, ['14:56', '16:56'], sp=305), X(DA, SO, ['15:56', '17:56']), window=W480), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Holubice – Pozořice
CUR = '720'
line(CUR, ['Pozořice, náměstí', 'Holubice, železniční stanice'], 'Holubice, železniční stanice – Holubice – Pozořice, hourly: Pozořice :28, Holubice :46. One bus. No bus runs between 8:46 and 13:28 (the game line runs all day).',
 sim('720', 60, 'Pozořice – Holubice, železniční stanice, 14 minutes each way.', leg('Pozořice, náměstí', 'Holubice, železniční stanice', 28), leg('Holubice, železniční stanice', 'Pozořice, náměstí', 46)))

# ------------------------------------------------------------------------------------------------ Rousínov town and Olšany
CUR = '731'; OL, VI, SL = 'Olšany', 'Rousínov, Vítovice', 'Rousínov, Slavíkovice'; KZ, CN = 'Rousínov, Kroužek', 'Rousínov, Čechyně, náves'
line(CUR, [RO, VI, OL],
 'Rousínov – Vítovice and Rousínov – Habrovany – Olšany. One bus runs Rousínov – Vítovice every hour (:05, back :17) until 16:17 and then Rousínov – Olšany by Vítovice (16:35, 17:35; back 17:07, 18:07). '
 'In the timetable it stands at the bus station 13:27 – 14:05 and 15:27 – 16:05, when the town line 732 runs (13:40 – 14:00, 15:45 – 15:55, same operator), so the real bus may run 732 too; '
 'no IDS JMK vehicle block links those afternoon trips (everyone changes), and joined they need 4 buses with 2-minute turns, apart 4 too (731 one, 732 three), so the lines are apart (card of 732). '
 'The other bus runs from Olšany: 13:07 and 15:17 round Rousínov, škola to Slavíkovice and back, 14:17 and 16:17 to Rousínov and 14:35 back. Each bus is one Simutrans line.',
 sim('731', 480, 'The Vítovice bus: Rousínov 13:05, 14:05, 15:05 and 16:05 to Vítovice and back at :17; Rousínov 16:35 by Vítovice to Olšany, Olšany 17:07 to Rousínov, Rousínov 17:35 to Olšany and Olšany 18:07 back by Vítovice. One bus.',
     X(RO, VI, '13:05'), X(VI, RO, '13:17'), X(RO, VI, '14:05'), X(VI, RO, '14:17'), X(RO, VI, '15:05'), X(VI, RO, '15:17'),
     X(RO, VI, '16:05'), X(VI, RO, '16:17'), X(RO, OL, '16:35'), X(OL, RO, '17:07'), X(RO, OL, '17:35'), X(OL, RO, '18:07'), window=W480),
 sim('731 Olšany', 480, 'The Olšany bus: Olšany 13:07 by Habrovany and Rousínov, škola to Slavíkovice, back 13:24; Olšany 14:17 to Rousínov, back 14:35; Olšany 15:17 to Slavíkovice, back 15:34; Olšany 16:17 to Rousínov (then the bus is free).',
     X(OL, SL, '13:07'), X(SL, OL, '13:24'), X(OL, RO, '14:17', notvia=[VI]), X(RO, OL, '14:35', notvia=[VI]), X(OL, SL, '15:17'), X(SL, OL, '15:34'), X(OL, RO, '16:17', notvia=[VI]),
     empty(RO, OL, 10, 'empty to Olšany for the next round'), window=W480))

CUR = '732'
line(CUR, [RO, KZ, CN],
 'A small town line in Rousínov: the bus station – Rousínovec – Kroužek – Čechyně, náves. Afternoon: 13:40 to Kroužek, on 13:45 to Čechyně, náves, back 13:55 (the bus station 14:00); '
 '15:45 to Kroužek and back 15:50. Kroužek, Rousínovec and Čechyně, náves have no other bus. In the timetable one bus turns at Kroužek and Čechyně in the same minute, back the way '
 'it came, and no IDS JMK feed link shows it; with 2-minute turns the five trips take three buses (each its own Simutrans line, with runs without passengers). In the timetable the '
 '731 Vítovice bus is free for these trips (card of 731); joined they need as many buses as apart, so the lines are apart.',
 sim('732', 480, 'Bus station 13:40 to Kroužek, back to the bus station without passengers, 15:45 to Kroužek, then back without passengers. One bus.',
     X(RO, KZ, '13:40'), empty(KZ, RO, 5, 'empty, no stops on the way'), X(RO, KZ, '15:45'), empty(KZ, RO, 5, 'empty, no stops on the way'), window=W480),
 sim('732 B', 480, 'Kroužek 13:45 to Čechyně, náves, back to Kroužek without passengers, 15:50 to the bus station, then to Kroužek without passengers. One bus.',
     X(KZ, CN, '13:45'), empty(CN, KZ, 10, 'empty, no stops on the way (by the bus station)'), X(KZ, RO, '15:50'), empty(RO, KZ, 5, 'empty, no stops on the way'), window=W480),
 sim('732 C', 480, 'Čechyně, náves 13:55 to the bus station (14:00), then back to Čechyně without passengers. One bus.',
     X(CN, RO, '13:55'), empty(RO, CN, 5, 'empty, no stops on the way'), window=W480))

# ------------------------------------------------------------------------------------------------ lines from Vyškov
CUR = '750'; OP, NS, DK = 'Vyškov, Opatovice, náves', 'Nové Sady', 'Vyškov, Dědice, kasárna'
line(CUR, [VA, DK, OP, 'Vyškov, Rychtářov, točna', NS],
 'Vyškov – Dědice – Opatovice and Vyškov – Dědice – Lhota – Rychtářov – Studnice – Nové Sady (five operators share the line). Opatovice: Vyškov 13:10, 14:10, 15:30, 16:30, 17:50; '
 'Opatovice 13:40, 14:28, 15:55, 16:55, 18:25. Nové Sady: Vyškov 13:30, 14:55, 16:50, 18:20 (13:30 and 18:20 round Opatovice), Nové Sady 12:33, 14:18, 15:44, 17:33. '
 'Five operators share the line; the game pairs the trips into two buses that switch between the roads: one line. '
 'Short trips Vyškov – Dědice, kasárna (13:50, 16:10, 17:20, 18:50; back 14:10, 16:30, 17:30, 19:00), Vyškov – Rychtářov (14:30; back 13:16, 15:15) and Vyškov – Studnice (15:50) are off the pattern; their stops are on the line. '
 'Dědice, kasárna 16:25 to Vyškov is the 756 from Podivice running on (card of 756).',
 sim('750', 480, 'Two buses. First: Vyškov 13:10 to Opatovice, back 13:40; 14:10, back 14:28 (it turns in the same minute); Vyškov 14:55 to Nové Sady, back 15:44; 16:50 to Nové Sady, back 17:33; '
     '18:20 round Opatovice to Nové Sady. Second: Nové Sady 12:33 to Vyškov; 13:30 round Opatovice to Nové Sady, back 14:18; Vyškov 15:30, 16:30, 17:50 to Opatovice, back 15:55, 16:55, 18:25. '
     'Each bus starts the other one\'s day in the next cycle. Opatovice 15 to 18 minutes, Nové Sady 42 (47 round Opatovice).',
     X(VA, OP, '13:10'), X(OP, VA, '13:40'), X(VA, OP, '14:10'), X(OP, VA, '14:28', lay=0), X(VA, NS, '14:55'), X(NS, VA, '15:44'), X(VA, NS, '16:50'), X(NS, VA, '17:33', lay=1), X(VA, NS, '18:20'),
     X(NS, VA, '12:33'), X(VA, NS, '13:30'), X(NS, VA, '14:18', lay=1), X(VA, OP, '15:30'), X(OP, VA, '15:55'), X(VA, OP, '16:30'), X(OP, VA, '16:55'), X(VA, OP, '17:50'), X(OP, VA, '18:25'),
     window=W480))

CUR = '756'; PO, RA = 'Podivice', 'Radslavice, Radslavičky'
line(CUR, [VA, 'Pustiměř, náves', RA, PO, DK],
 'Vyškov – Pustiměř – Radslavice – Podivice, and short trips to Radslavice, Radslavičky. Each of the two buses is one Simutrans line. '
 'One bus runs on as 750 (IDS JMK vehicle block): Podivice 15:57 round Radslavice and sídliště V. Nejedlého to Dědice, kasárna (16:25), on as 750 to Vyškov (16:35).',
 sim('756', 480, 'One bus: Vyškov 13:07 to Podivice, back 13:51; Vyškov 15:02 to Radslavičky and back empty; Vyškov 16:17 to Podivice; Podivice 18:04 to Dědice, kasárna and back 18:32; then empty to Vyškov.',
     X(VA, PO, '13:07'), X(PO, VA, '13:51'), X(VA, RA, '15:02'), empty(RA, VA, 20), X(VA, PO, '16:17'), X(PO, DK, '18:04'), X(DK, PO, '18:32'), empty(PO, VA, 30), window=W480),
 sim('756 + 750', 480, 'The other bus: Podivice 13:04 to Vyškov; Vyškov 14:07 to Radslavičky, back 14:35; Vyškov 15:17 to Podivice; Podivice 15:57 to Dědice, kasárna, on at once as 750 to Vyškov (16:35); then empty to Podivice.',
     X(PO, VA, '13:04'), X(VA, RA, '14:07'), X(RA, VA, '14:35'), X(VA, PO, '15:17'), X(PO, DK, '15:57', note='on as 750'), leg8('750', DK, VA, sp=150, note='on at once from Dědice'),
     empty(VA, PO, 35), window=W480))

CUR = '957'; PZ, ZE = 'Pustiměř, ZŠ', 'Želeč'
line(CUR, [VA, PZ, 'Drysice', ZE], 'Vyškov – Pustiměř – Drysice – Želeč (– Prostějov in the morning). Afternoon: Vyškov 14:32 to Pustiměř, ZŠ; Pustiměř, ZŠ 16:35 to Želeč; evening Vyškov 20:17 to Želeč and back 20:47. '
 'Drysice and Želeč are also on 780957 (the same line under the Olomoucký licence, Prostějovsko sheet); once that sheet is modelled this card becomes a listed variant.',
 sim('957', 480, 'One bus, its real trips: Vyškov 14:32 to Pustiměř, ZŠ (18 minutes), Pustiměř 16:35 to Drysice and Želeč (12 minutes), Želeč 20:47 back to Vyškov (27 minutes). The cycle repeats the 20:47 at 12:47, when no bus runs.',
     X(VA, PZ, '14:32'), X(PZ, ZE, '16:35'), X(ZE, VA, '20:47'), window=['14:00', '21:00']))

CUR = '751'; LY = 'Lysovice, obecní úřad'
line(CUR, [VA, LY], 'Vyškov – Rostěnice-Zvonovice – Lysovice, one bus: Vyškov 14:05, 15:05, 16:35, 18:35, Lysovice 13:05, 14:35, 15:35, 16:55.',
 sim('751', 480, 'Vyškov – Lysovice, 20 minutes; the real trips.', X(VA, LY, ['14:05', '15:05', '16:35', '18:35']), X(LY, VA, ['13:05', '14:35', '15:35', '16:55'], lay=0), window=W480))

CUR = '752'; VZ = 'Vážany'
line(CUR, [VA, 'Topolany', 'Prusy-Boškůvky, Boškůvky', VZ], 'Vyškov – Topolany – Moravské Prusy – Boškůvky – Vážany: Vyškov 14:08, 14:41, 15:11, 16:36, 18:26, Vážany 13:02, 14:43, 15:09, 15:43, 17:13. '
 'Two buses between 14:40 and 15:30, one otherwise.',
 sim('752', 480, 'Vyškov – Vážany through Boškůvky, 28 minutes; back without Boškůvky, 22 minutes; the real trips.',
     X(VA, VZ, ['14:08', '14:41', '15:11', '16:36', '18:26']), X(VZ, VA, ['13:02', '14:43', '15:09', '15:43', '17:13'], lay=0), window=W480))

CUR = '753'; PA, MO, ME = 'Pačlavice', 'Morkovice-Slížany, Morkovice, náměstí', 'Medlovice, rozcestí 1.0'
line(CUR, [VA, ME, 'Švábenice', 'Dětkovice', PA, MO, 'Ivanovice na Hané, autobusová stanice'],
 'Vyškov – Rybníček – Medlovice – Švábenice – Dětkovice – Pačlavice (– Morkovice): Vyškov 14:41, 16:16, 17:21, 18:21, Pačlavice 12:59, 15:34, 17:04, 19:09. '
 'Vyškov 15:21 to Morkovice and Morkovice 16:28 back are off the pattern (the road of 983). Short trips to and from Dětkovice (13:54, 14:09; 14:37) and Ivanovice – Pačlavice (13:46, 13:57, 14:37, 18:04, 18:21) '
 'are off the pattern; their stops are on 753, 754 and 983. One bus runs on as 754 (IDS JMK vehicle block): Vyškov 15:04 to Medlovice, rozcestí (15:25), on as 754 to Orlovice (15:34).',
 sim('753 + 754', 480, 'Two buses, as they run. First: Pačlavice 12:59 to Vyškov; Vyškov 14:41, 16:16, 18:21 to Pačlavice and Pačlavice 15:34, 17:04, 19:09 back (30 minutes). '
     'Second: Vyškov 15:04 as 753 to Medlovice, rozcestí (21 minutes), on at once as 754 to Moravské Málkovice and Orlovice (15:34), everyone off, empty back to Vyškov; Vyškov 17:21 to Pačlavice.',
     X(PA, VA, '12:59'), X(VA, PA, '14:41'), X(PA, VA, '15:34'), X(VA, PA, '16:16'), X(PA, VA, '17:04'), X(VA, PA, '18:21'), X(PA, VA, '19:09'),
     X(VA, ME, '15:04', note='on as 754'), leg8('754', ME, 'Orlovice', sp=501, note='on at once from Medlovice'), empty('Orlovice', VA, 30), X(VA, PA, '17:21'), window=W480))

CUR = '754'; ORL, IV = 'Orlovice', 'Ivanovice na Hané, autobusová stanice'
line(CUR, [IV, ME, ORL, VA], 'Ivanovice na Hané – Medlovice – Moravské Málkovice – Orlovice: Ivanovice 14:21, 14:51, 15:31, 16:26, 17:31, 18:31, Orlovice 13:00, 14:50, 15:30, 17:05, 17:30, 19:10. '
 'Two buses. Once a day the bus runs Vyškov 13:18 – Orlovice (round Ivanovice, Chvalkovice na Hané) and Orlovice 14:20 – Vyškov. '
 'Medlovice, rozcestí 15:25 to Orlovice is the 753 from Vyškov running on (card of 753). Orlovice 15:45 to Moravské Málkovice is off the pattern.',
 sim('754', 480, 'Ivanovice – Orlovice, 19 minutes; the real trips. The 15:30 from Orlovice goes round Ivanovice, Chvalkovice na Hané (31 minutes).',
     X(IV, ORL, ['14:21', '14:51', '15:31', '16:26', '17:31', '18:31']), X(ORL, IV, ['13:00', '14:50', '15:30', '17:05', '17:30', '19:10']), window=W480),
 sim('754 Vyškov', 480, 'Vyškov 13:18 through Ivanovice and Chvalkovice na Hané to Orlovice (52 minutes), Orlovice 14:20 back to Vyškov (38 minutes). One bus.',
     X(VA, ORL, '13:18'), X(ORL, VA, '14:20'), window=W480))

CUR = '983'
line(CUR, [VA, MO], 'Vyškov – Heroltice – Rybníček – Švábenice – Dětkovice – Pačlavice – Morkovice (licence of Zlínský kraj; named "– Brno", but no trip runs beyond Vyškov). '
 'Afternoon: Vyškov 13:35 and 16:50, Morkovice 14:44. Morkovice is also served by 771280 (Kroměřížsko sheet) and 780934 (Prostějovsko sheet); once those sheets are modelled this card becomes a listed variant.',
 sim('983', 480, 'Vyškov – Morkovice, 28 minutes; the real 13:35 out and 14:44 back, one bus. The 16:50 is off the pattern.', X(VA, MO, '13:35'), X(MO, VA, '14:44'), window=W480))

CUR = '156'; BD = 'Bohdalice-Pavlovice, Bohdalice'
line(CUR, [VA, BD, BA], 'Vyškov – Hlubočany – Kučerov – Bohdalice – Kozlany – Bučovice, hourly: Vyškov :05 (12:05 – 17:05), Bučovice :06 (12:06 – 17:06). Slots with no bus: 18:05 and 18:06 (to check); the evening 18:35 and 19:08 are off the pattern. '
 'Short trips Bohdalice – Vyškov (14:05, 14:58, 16:58) are off the pattern; their stops are on the line. Vyškov 14:35 to Bohdalice runs on as 166 to Brankovice (card of 166).',
 sim('156', 60, 'Vyškov – Bučovice, 41 minutes; back 44 minutes.', leg(VA, BA, 5), leg(BA, VA, 6)))

CUR = '166'; BK, BZ, BM = 'Brankovice, škola', 'Brankovice, železniční stanice', 'Brankovice, motorest'
line(CUR, [VA, BD, 'Hvězdlice, Nové Hvězdlice', BK, BZ, BM],
 'Vyškov – Pavlovice – Bohdalice – Hvězdlice – Chvalkovice – Nemochovice – Brankovice. Afternoon: Vyškov 13:02 to Brankovice, škola, back 14:03; Vyškov 16:02 to Brankovice, železniční stanice, back 16:59. '
 'One bus runs on (IDS JMK vehicle block): 156 from Vyškov at 14:35 goes on from Bohdalice as 166 to Brankovice, železniční stanice (15:25), back 15:27 to Bohdalice and 15:58 to Vyškov. '
 'Short trips Vyškov – Bohdalice (14:32, 15:02, 16:37), Bohdalice – Brankovice (17:28) and Vyškov 18:32 to Brankovice are off the pattern; their stops are on the lines.',
 sim('166', 480, 'One bus: Vyškov 13:02 – Brankovice, škola, 14:03 back; Vyškov 16:02 – Brankovice, železniční stanice, 16:59 back. About 52 minutes each way.',
     X(VA, BK, '13:02'), X(BK, VA, '14:03'), X(VA, BZ, '16:02'), X(BZ, VA, '16:59'), window=W480),
 sim('156 + 166', 480, 'Vyškov 14:35 as 156 to Bohdalice (22 minutes), on at once as 166 by Kozlany, Hvězdlice and Nemochovice to Brankovice, železniční stanice (15:25); back 15:27 to Bohdalice and 15:58 by Pavlovice to Vyškov (16:22).',
     X8('156', VA, BD, '14:35', note='on as 166'), leg(BD, BZ, sp=107, note='on at once from Bohdalice'), X(BZ, BD, '15:27'), X(BD, VA, '15:58'), window=W480))

CUR = '167'; BL = 'Blansko, autobusová stanice'
line(CUR, [VA, 'Senetářov, MŠ', 'Krásensko', BL], 'Vyškov – Drnovice – Ruprechtov – Podomí – Senetářov – Jedovnice – Blansko: Vyškov 12:45, 13:45, 14:45, 15:45, Blansko 13:37, 14:37, 15:13, 16:15, 17:13. '
 'More buses come from Blansko than go there: the Blansko 13:37 is off the pattern. '
 'Short trips Vyškov – Senetářov (12:05, 17:05, 18:30; back 12:41, 19:21) and Vyškov – Krásensko (14:25, back 14:55) are off the pattern; their stops are on the line.',
 sim('167', 480, 'Vyškov – Blansko, 65 minutes; back about 60 minutes; the real trips.', X(VA, BL, ['12:45', '13:45', '14:45', '15:45']), X(BL, VA, ['14:37', '15:13', '16:15', '17:13']), window=W480))

# ------------------------------------------------------------------------------------------------ lines from Bučovice and Nesovice
CUR = '640'; RS = 'Rašovice, škola'
line(CUR, [BA, 'Křižanovice, železniční stanice', RS], 'Bučovice – Marefy – Křižanovice – Rašovice, one bus: Bučovice 13:36 (from u školy), 14:29, 16:21, 17:51, Rašovice 12:45, 14:00, 15:50, 17:20. '
 'Between those the bus runs short trips Rašovice – Křižanovice, železniční stanice (Rašovice 14:50, 15:20, 16:50, 18:50; back 15:12, 15:37, 17:02, 19:00): off the pattern, their stops are on the line.',
 sim('640', 480, 'Bučovice – Rašovice, about 20 minutes; the real trips.', X(BA, RS, ['13:41', '14:29', '16:21', '17:51']), X(RS, BA, ['12:45', '14:00', '15:50', '17:20'], lay=0), window=W480))

CUR = '641'; MR = 'Mouřínov'
line(CUR, [BA, MR], 'Bučovice – Mouřínov, one bus: Bučovice 14:05 (from u školy), 15:20, 16:10, 18:10, Mouřínov 14:38, 15:38, 16:38, 18:38.',
 sim('641', 480, 'Bučovice – Mouřínov, 13 minutes; the real trips.', X(BA, MR, ['14:10', '15:20', '16:10', '18:10']), X(MR, BA, ['14:38', '15:38', '16:38', '18:38']), window=W480))

CUR = '644'; KS = 'Kojátky, Šardičky'
line(CUR, [BA, 'Bučovice, Černčín', KS], 'Bučovice – Černčín – Kojátky, one bus: Bučovice 13:38, 14:38, 16:08, 18:08, Kojátky 12:32, 14:02, 15:02, 16:32.',
 sim('644', 480, 'Bučovice – Kojátky, Šardičky, about 20 minutes; the real trips.', X(BA, KS, ['13:38', '14:38', '16:08', '18:08']), X(KS, BA, ['12:32', '14:02', '15:02', '16:32']), window=W480))

CUR = '643'; HV, CH, NV = 'Hvězdlice, Nové Hvězdlice', 'Chvalkovice', 'Nevojice, točna'
line(CUR, [BA, BU, NZ, HV, CH, BK], 'Bučovice – Nesovice – Uhřice – Hvězdlice – Chvalkovice – Nemochovice – Brankovice, school-day trips. Each of the two afternoon buses is one Simutrans line. '
 'Every afternoon trip is typed.',
 sim('643', 480, 'One bus: Brankovice, škola 13:05 to Bučovice, u školy; 14:01 back to Brankovice; 15:00 to Bučovice; Bučovice 16:06 to Hvězdlice; Hvězdlice 16:55 to Nesovice; empty to Bučovice; 18:06 to Brankovice, motorest.',
     X(BK, BU, '13:05'), X(BU, BK, '14:01'), X(BK, BA, '15:00'), X(BA, HV, '16:06'), X(HV, NZ, '16:55'), empty(NZ, BA, 12), X(BA, BM, '18:06'), empty(BM, BK, 3), window=W480),
 sim('643 Nesovice', 480, 'The other bus: Bučovice, u školy 13:25 to Nesovice; Nesovice 14:42 back; Bučovice, u školy 15:01 by Hvězdlice to Chvalkovice; Chvalkovice 15:50 to Nesovice; Nesovice 18:35 to Bučovice.',
     X(BU, NZ, '13:25'), X(NZ, BU, '14:42'), X(BU, CH, '15:01'), X(CH, NZ, '15:50'), X(NZ, BA, '18:35'), empty(BA, BU, 3), window=W480))

CUR = '650'; KN, KV = 'Koryčany, náměstí', 'Koryčany, závod'
line(CUR, [BD, NZ, 'Nemotice, železniční stanice', KN, KV], 'Bohdalice – Milonice – Nesovice – Nemotice – Mouchnice – Koryčany, school-day trips. Each of the two afternoon buses is one Simutrans line. '
 'One bus comes from Brankovice as 651 and runs on at Nesovice (IDS JMK vehicle block): Brankovice, škola 13:05 → Nesovice 13:19 → 650 at 13:22 to Koryčany, závod (13:44). That bus is the line 651 + 650 here.',
 sim('651 + 650', 480, 'One bus as it runs: Brankovice, škola 13:05 as 651 to Nesovice, on as 650 at 13:22 to Koryčany, závod; 14:17 to Bohdalice; 14:56 to Koryčany; 16:00 to Nesovice; 16:22 to Koryčany; 17:20 to Nesovice; then empty to Brankovice.',
     X8('651', BK, NZ, '13:05', note='on as 650'), X(NZ, KV, '13:22'), X(KV, BD, '14:17'), X(BD, KN, '14:56'), X(KN, NZ, '16:00'), X(NZ, KN, '16:22'), X(KN, NZ, '17:20'),
     empty(NZ, BK, 10), window=W480),
 sim('650', 480, 'The other bus: Koryčany 13:20 to Bohdalice; empty to Nesovice; 14:22 to Nemotice and back 14:32; Nesovice 16:39 to Bohdalice; 16:56 to Koryčany; 18:20 to Nemotice, železniční stanice and back 18:31.',
     X(KN, BD, '13:20'), empty(BD, NZ, 16), X(NZ, 'Nemotice', '14:22', lay=1), X('Nemotice', NZ, '14:32', lay=0), X(NZ, BD, '16:39'), X(BD, KN, '16:56', lay=1),
     X(KN, 'Nemotice, železniční stanice', '18:20'), X('Nemotice, železniční stanice', KN, '18:31', lay=1), window=W480))

CUR = '651'; KT, ST = 'Kožušice, točna', 'Střílky, náměstí'
line(CUR, [NZ, 'Dobročkovice', BK, KT, ST], 'Nesovice – Dobročkovice – Brankovice – Malínky – Kožušice (– Střílky), school-day trips; one afternoon bus. '
 'Brankovice, škola 13:05 to Nesovice runs on as 650 (card of 650). Nesovice 13:44 to Brankovice, škola and back 14:03 are off the pattern; their stops are on the line.',
 sim('651', 480, 'One bus: Nesovice 13:49 to Střílky, back 14:57; 15:29 to Kožušice, back 15:55; 16:24 to Střílky, empty back; 17:19 to Kožušice, back 18:05.',
     X(NZ, ST, '13:49'), X(ST, NZ, '14:57'), X(NZ, KT, '15:29'), X(KT, NZ, '15:55'), X(NZ, ST, '16:24'), empty(ST, NZ, 25), X(NZ, KT, '17:19'), X(KT, NZ, '18:05'), window=W480))

# ------------------------------------------------------------------------------------------------ Vyškov town lines
CUR = '741'; PK, FR, PU, RG = 'Vyškov, poliklinika', 'Vyškov, Fritzmeier', 'Vyškov, Pustiměřská', 'Vyškov, Remagg'
WHERE = 'Lines 741 and 742 are the two halves of one round: 741 from poliklinika through the bus station, Palánek and Tyršova to Fritzmeier, 742 back through Na vyhlídce and Agrodům. '
line(CUR, [PK, VA, RG, FR, PU], WHERE + 'Hourly in the morning with one bus; in the afternoon two buses, each one Simutrans line: '
 'poliklinika 13:15, 14:40, 15:10, 15:40, 16:20, 17:15 and the bus station 13:40 (to Pustiměřská), Fritzmeier 15:10, 15:40, 16:10, 17:10, Pustiměřská 14:12, 14:25, Remagg 17:42.',
 sim('741 + 742', 480, 'One bus: poliklinika 13:15 to Pustiměřská, back 14:12 as 742; 14:40 to Fritzmeier, back 15:10; 15:40 to Fritzmeier, back 16:10; 17:15 to Remagg, back 17:42.',
     X(PK, PU, '13:15'), X8('742', PU, PK, '14:12'), X(PK, FR, '14:40'), X8('742', FR, PK, '15:10'), X(PK, FR, '15:40'), X8('742', FR, PK, '16:10'), X(PK, RG, '17:15'), X8('742', RG, PK, '17:42'), window=W480),
 sim('741 + 742 B', 480, 'The other bus: the bus station 13:40 to Pustiměřská, back 14:25 as 742; poliklinika 15:10 to Fritzmeier, back 15:40; 16:20 to Fritzmeier, back 17:10; then empty to the bus station.',
     X(VA, PU, '13:40'), X8('742', PU, PK, '14:25'), X(PK, FR, '15:10'), X8('742', FR, PK, '15:40'), X(PK, FR, '16:20'), X8('742', FR, PK, '17:10'), empty(PK, VA, 5), window=W480))
CUR = '742'; line(CUR, [FR, PK], WHERE + 'It is on the card of 741.')

CUR = '743'
line(CUR, [VA, PK], 'The bus station – Palánek – Tyršova – Joklova – sídliště Osvobození – poliklinika and back, one bus every 50 minutes: the bus station 13:14, 14:04, 14:54, 15:44, 16:24 (then 17:24, 18:24), '
 'poliklinika 13:40, 14:30, 15:20, 16:10, 16:50. The 16:24 / 16:50 round is a second bus; the 17:24 and 18:24 are off the pattern.',
 sim('743', 480, 'One bus: the bus station to poliklinika in 22 minutes, back in 20; the real trips.',
     X(VA, PK, ['13:14', '14:04', '14:54', '15:44', '16:24']), X(PK, VA, ['13:40', '14:30', '15:20', '16:10', '16:50']), window=W480))

CUR = '744'; NV2, DK2, VT = 'Vyškov, Na vyhlídce', 'Vyškov, Dědice, kasárna', 'Vyškov, VTÚPV'
line(CUR, [NV2, DK2, FR, VT], 'Na vyhlídce – Tyršova – Dědice, kasárna, with trips to Fritzmeier and VTÚPV: one bus. VTÚPV has no other bus.',
 sim('744', 480, 'One bus: Na vyhlídce 13:00 to Dědice, kasárna; 13:25 to Fritzmeier; 14:10 to Dědice; 14:35 to Na vyhlídce; 15:05 to VTÚPV; 15:30 to Na vyhlídce; 15:50 to Dědice; 16:10 to Na vyhlídce.',
     X(NV2, DK2, '13:00'), X(DK2, FR, '13:25'), X(FR, DK2, '14:10'), X(DK2, NV2, '14:35'), X(NV2, VT, '15:05'), X(VT, NV2, '15:30'), X(NV2, DK2, '15:50', lay=0), X(DK2, NV2, '16:10'), window=W480))

c['lines'] = LINES
c['unmodelled'] = {}
CUR = '602'
c['coverage_exceptions'] = {S('Holubice, nadjezd'): 'On line 106 (Břeclavsko · Hodonínsko sheet), 18 buses 13:00 – 19:00.'}
CUR = '610'
c['coverage_exceptions'][S('Klobouky u Brna, Bohumilice')] = 'On line 541 (Břeclavsko · Hodonínsko sheet).'
c['owner_checks'] = [
 ['630', '630 every 60 has slots with no bus: Šaratice 18:31 towards Lovčičky (Hodějice 17:47), Hodějice 18:47 (the 19:31 at Šaratice starts at Slavkov), Otnice 13:50 and 17:50 towards Hodějice (Lovčičky 13:44, 17:44).',
  'type the real through buses only (5 + 5 at Šaratice and Otnice on a 480 cycle): 4 buses (counted with the old same-minute turns), as many as the every-60 line now needs with 2 minutes at Lovčičky.'],
 ['156', '156 every 60 has the slots 18:05 from Vyškov and 18:06 from Bučovice with no bus (the evening buses are 18:35 and 19:08).',
  'type the real trips on a 480 cycle (7 + 7 with the evening buses): the same 2 buses.']]
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable.']]
# Card texts after the 2-minute turns (19 Dec 2026): the bus counts and the same-minute turns the cards named
TXT2 = {
 ('602', '602'): [('', ' Four buses: at Bučovice the bus waits at least 2 minutes (the timetable turns it in 1 minute).')],
 ('630', '630'): [('', ' Four buses: at Lovčičky the bus waits at least 2 minutes (the timetable turns it in 1 minute).')],
 ('632', '632'): [('the bus turns at Slavkov in the same minute, as in the timetable.', 'the timetable turns the bus at Slavkov in the same minute; with 2 minutes there it takes two buses.')],
 ('640', '640'): [('', ' The 14:00 from Rašovice leaves in the minute the bus arrives; with 2 minutes there it takes two buses.')],
 ('650', '650'): [('14:22 to Nemotice and back 14:32', '14:22 to Nemotice and back 14:32 (the timetable turns it there in the same minute; with 2 minutes the line takes two buses)')],
 ('751', '751'): [('', ' The 16:55 from Lysovice leaves in the minute the bus arrives; with 2 minutes there it takes two buses.')],
 ('751', None): [('Lysovice, one bus:', 'Lysovice, one bus (two in the game, one turn at Lysovice being too short):')],
 ('752', '752'): [('', ' At Vážany the 15:09 leaves in the minute the 14:41 arrives; with 2 minutes there it takes three buses.')],
}
for (L_, sn_), reps_ in TXT2.items():
    o_ = LINES[L_] if sn_ is None else next(x for x in LINES[L_]['sim'] if x['name'] == sn_)
    k_ = 'note' if sn_ is None else 'why'
    for a_, b_ in reps_:
        if not a_: o_[k_] += b_; continue
        assert a_ in o_[k_], (L_, sn_, a_); o_[k_] = o_[k_].replace(a_, b_, 1)
# Switching joins recounted with 2-minute turns (coordinator round 3, 19 Dec 2026)
TXT3 = {
 ('741', '741 + 742'): [('', ' A switching join (no IDS JMK vehicle block where the number changes, everyone changes): joined 2 buses with 741 + 742 B, apart 4 (741 two, 742 two), counted with 2-minute turns, so joined.')],
 ('741', '741 + 742 B'): [('', ' A switching join (no IDS JMK vehicle block where the number changes, everyone changes): joined 2 buses with 741 + 742, apart 4 (741 two, 742 two), counted with 2-minute turns, so joined.')],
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
 ('602', '602', 1, 'Bučovice, autobusová stanice'),
 ('630', '630', 1, 'Lovčičky'),
 ('632', '632', 1, 'Slavkov u Brna, autobusová stanice'),
 ('640', '640', 1, 'Rašovice, škola'),
 ('650', '650', 3, 'Nemotice'),
 ('751', '751', 1, 'Lysovice, obecní úřad'),
 ('752', '752', 1, 'Vážany')]
for L_, sn_, i_, fr_ in TURN2:
    g_ = next(x for x in LINES[L_]['sim'] if x['name'] == sn_)['legs'][i_]
    assert g_['fr'] == fr_ and not g_.get('untimed'), (L_, sn_, i_, g_['fr'])
    g_['lay'] = 2
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

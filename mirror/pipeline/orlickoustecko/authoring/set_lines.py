"""The line designs of the Orlickoústecko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 (11 Dec 2026, timetable of Tue 15 Dec 2026), the same way as Svitavsko; the reasoning
is in method-check-2026-12-11.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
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
def path(sp, L=None): return next(t['S'] for t in T[L or CUR] if t['sp'] == sp)
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        t = next(t for t in T[CUR] if t['sp'] == sp); i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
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
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    """a core point: a stop of the line, or (on a joint card) the exact name of a stop of the line it runs on as"""
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

LA, MT, SA = 'Lanškroun, autobusové nádraží', 'Moravská Třebová, autobusové nádraží', 'Svitavy, autobusové nádraží'
US, UZ, CT = 'Ústí nad Orlicí, autobusové nádraží', 'Ústí nad Orlicí, železniční stanice', 'Česká Třebová, Terminál Jana Pernera'
VM, CK, CZ = 'Vysoké Mýto, autobusové nádraží', 'Choceň, kino', 'Choceň, železniční stanice'
LE, ZA, JA = 'Letohrad, autobusové nádraží', 'Žamberk, autobusové nádraží', 'Jablonné nad Orlicí, autobusová stanice'
KR, KZ, LI, DC = 'Králíky, autobusová stanice', 'Králíky, železniční stanice', 'Litomyšl, autobusové nádraží', 'Dolní Čermná, náměstí'
TA = 'Tatenice, točna'

# ------------------------------------------------------------------------------------------------ Lanškroun, Moravská Třebová
CUR = '870'; AS = 'Anenská Studánka, rozcestí'
line(CUR, [LA, TA, 'Třebařov, škola', MT],
 'Lanškroun – Tatenice – Třebařov – Moravská Třebová, hourly: Lanškroun :45 from 15:45 (:30 earlier), Moravská Třebová :35 until 16:35 (then 17:45 and 18:45 straight). '
 'The 15:05, 16:05 and 18:05 from Svitavy (line 910) run on from Lanškroun as 870 to Moravská Třebová, so 910 by Rudoltice and 870 are one Simutrans line. The way back of those buses is not in the timetable; '
 'the line goes back on the real 870 by Koruna and the real 910 from Lanškroun at :20, which leaves only until 15:20 (Lanškroun 16:20 and 17:20 have no real bus). The :35 from Moravská Třebová go round by Koruna. '
 'Short trips Lanškroun – Tatenice (12:00 and 15:00, back 7:14 and 14:19) bring the bus of line 871. The 13:45 ends at Třebařov, škola at 14:11; the only bus leaving there '
 'afterwards is the 860 at 14:21 to Lanškroun. The 15:10 goes by Žichlínek, the 18:45 by Koruna.',
 sim('910 + 870', 60, 'Svitavy :05 – Lanškroun as 910 by Rudoltice, on from Lanškroun :45 as 870 to Moravská Třebová (all three M-row buses, 15:05, 16:05 and 18:05, run through); '
     'back from Moravská Třebová :35 as 870 by Koruna and from Lanškroun :20 as 910 by Rudoltice. Every hour, so it carries all of 910 by Rudoltice and all of 870 at :45 / :35. '
     'Four buses: the bus stands 50 minutes at Lanškroun before the :20, as nothing faster goes back (the real :20 runs only until 15:20).',
     leg8('910', SA, LA, 5, notvia=[AS], sp=11), leg(LA, MT, 45, notvia=['Žichlínek, prodejna'], sp=21, note='the bus runs on as 870'),
     leg(MT, LA, 35, via=['Koruna, točna'], sp=20), leg8('910', LA, SA, 20, notvia=[AS], sp=16, note='the bus runs on as 910'), window=['15:00', '17:00']),
 sim('870 Tatenice + 871', 480, 'One bus: Lanškroun 12:00 to Tatenice as 870, then as 871 Tatenice – Herbortice 12:14, Herbortice 12:39, Tatenice 13:19, '
     'Herbortice 13:44, and back from Tatenice 14:19 to Lanškroun as 870. It changes number at Tatenice. The second round from 15:00 runs other minutes and ends elsewhere.',
     leg(LA, TA, '12:00', notvia=['Tatenice, škola'], sp=71), leg8('871', TA, 'Herbortice, točna', '12:14', sp=6, note='the bus runs on as 871'),
     leg8('871', 'Herbortice, točna', TA, '12:39', sp=7), leg8('871', TA, 'Herbortice, točna', '13:19', sp=8),
     leg8('871', 'Herbortice, točna', TA, '13:44', sp=9), leg(TA, LA, '14:19', notvia=['Tatenice, škola'], sp=74, note='the bus runs on as 870')),
 anchor='16:00')
CUR = '871'
line(CUR, [TA, 'Cotkytle, obecní úřad', 'Herbortice, točna'], 'Tatenice – Strážná – Cotkytle – Herbortice. On the card of 870: one bus runs 871 and the short 870 trips '
 'Lanškroun – Tatenice (870 12:00 on as 871 12:14, 871 13:44 on as 870 14:19). The Simutrans line is its 12:00 – 14:35 round, every 8 hours; the later trips (Tatenice 15:14, 16:14, 18:04, '
 'Herbortice 15:49, Cotkytle 16:59) are off the pattern on the same road.')
CUR = '910'
line(CUR, [SA, 'Opatov, obecní úřad', LA], 'Svitavy – Opatov – Lanškroun. Its card is on the Svitavsko sheet. Its buses by Rudoltice from Svitavy at 15:05, 16:05 and 18:05 run on from '
 'Lanškroun as 870 to Moravská Třebová, so 910 by Rudoltice (Svitavy :05, Lanškroun :20, every hour) is drawn here, on the card of 870, as 910 + 870. 910 by Luková stays on the Svitavsko card.')

CUR = '860'; RH = 'Rychnov na Moravě, horní'
line(CUR, [LA, 'Rychnov na Moravě, kostel', MT],
 'Hourly Lanškroun – Rychnov na Moravě – Moravská Třebová: Lanškroun :40 (18:35), Moravská Třebová :45 (13:40). The 12:40 and 14:40 from Lanškroun and the 13:40 from Moravská Třebová '
 'go up to Rychnov na Moravě, horní and back, all run by one bus; after 15:20 no bus goes there. The Simutrans lines take the 12:40 / 13:40 that way, every eight hours, and the other hours straight. '
 'The 14:21 from Třebařov is the bus of the 870 13:45.',
 sim('860', 480, 'Hourly Lanškroun :40 – Moravská Třebová (35 minutes), back :45 (40 minutes), in seven hours of eight: the eighth hour (Lanškroun 12:40, Moravská Třebová 13:40) is the run by Rychnov na Moravě, horní.',
     leg(LA, MT, ['13:40', '14:40', '15:40', '16:40', '17:40', '18:40', '19:40'], notvia=[RH], sp=19), leg(MT, LA, ['14:45', '15:45', '16:45', '17:45', '18:45', '19:45', '20:45'], notvia=[RH], sp=26)),
 sim('860 Rychnov horní', 480, 'Lanškroun 12:40 by Rychnov na Moravě, horní to Moravská Třebová (40 minutes), back 13:40 the same way (40 minutes). One bus; Rychnov, horní and zbrojnice have no other bus.',
     leg(LA, MT, '12:40', via=[RH], sp=13), leg(MT, LA, '13:40', via=[RH], sp=16)), anchor='15:30')

CUR = '904'; US_ = US
line(CUR, [DC, 'Dolní Dobrouč, Na Rychtě', US, LA],
 'Hourly Dolní Čermná – Dolní Dobrouč – Ústí nad Orlicí: Dolní Čermná :01, Ústí :25. The same buses run 904 and 907: every 907 from Lanškroun (13:46, 14:46, 15:46, 16:46, 17:36) '
 'runs on at Ústí as 904 to Dolní Čermná, and the 904 from Dolní Čermná at 13:01, 16:01 and 17:01 run on as 907 to Lanškroun; the 17:38 from Ústí goes by Rudoltice (on 911), not Skleněný vrch. The 14:01 reaches Ústí 5 minutes before the 907 at 14:38 '
 '(no through-bus record); after the 15:01 no 907 leaves until 16:38, so the hourly Simutrans line has one Ústí → Lanškroun run more than the timetable (15:38). So 904 and 907 are one line.',
 sim('904 + 907', 60, 'Dolní Čermná :01 – Ústí nad Orlicí as 904, on from Ústí :38 to Lanškroun as 907, back from Lanškroun :46 as 907 and from Ústí :25 on as 904. '
     'The bus changes number at Ústí nad Orlicí, autobusové nádraží, and stands there 5 or 6 minutes. Three buses; apart they would need four.',
     leg(DC, US, 1, sp=18), leg8('907', US, LA, 38, sp=18, note='the bus runs on as 907'),
     leg8('907', LA, US, 46, sp=17), leg(US, DC, 25, sp=17, note='the bus runs on as 904'), window=['13:30', '15:30']), anchor='16:00')
CUR = '907'
line(CUR, [LA, 'Ostrov, pošta', US], 'Lanškroun – Ostrov – Ústí nad Orlicí. On the card of 904: the same buses run both, and every bus changes number at Ústí nad Orlicí.')

CUR = '906'; DH = 'Ústí nad Orlicí, Dolní Houžovec'
line(CUR, [US, DH, LA],
 'Ústí nad Orlicí – Knapovec – Horní and Dolní Houžovec, out and back by one bus: Ústí 12:50 and 14:30, Dolní Houžovec 13:20 and 15:00. The 13:20 goes back by Rieter, the hospital and Letohradská '
 'instead of the town railway stop, as the line runs (those stops are on 900 and 904 + 907). '
 'The 15:40 and 18:40 from Ústí run on through Horní Dobrouč and Ostrov to Lanškroun and do not come back; their stops past Dolní Houžovec are on 911 and 904 + 907.',
 sim('906', 480, 'Ústí nad Orlicí – Dolní Houžovec, the real 12:50 and 14:30 out, 13:20 and 15:00 back.',
     leg(US, DH, ['12:50', '14:30'], sp=11), leg(DH, US, ['13:20', '15:00'], sp=14)))

CUR = '911'
line(CUR, [LA, 'Rudoltice, točna', 'Dolní Dobrouč, Na Rychtě', LE], 'Hourly Lanškroun – Rudoltice – Ostrov – Dolní Dobrouč – Letohrad, :36 from both ends. Neither end has a 17:36.',
 sim('911', 60, 'Lanškroun – Letohrad, 46 minutes each way. Two buses.', leg(LA, LE, 36, sp=17), leg(LE, LA, 36, sp=18)))

CUR = '912'
line(CUR, [LA, 'Bystřec, kostel', JA], 'Hourly Lanškroun – Horní Čermná – Bystřec – Jablonné nad Orlicí: Lanškroun :29, Jablonné :52.',
 sim('912', 60, 'Lanškroun – Jablonné nad Orlicí, 36 to 38 minutes. Three buses: a bus is back in Lanškroun at :30, a minute after the next one leaves.',
     leg(LA, JA, 29, sp=19), leg(JA, LA, 52, sp=20)))

CUR = '913'; HC = 'Horní Čermná, Krčma'
line(CUR, [LA, DC, 'Verměřovice, železniční zastávka', LE],
 'Hourly Lanškroun – Horní Čermná – Dolní Čermná – Verměřovice – Letohrad: Lanškroun :36, Letohrad :41. A second bus runs Lanškroun 12:36 and 14:36 to Dolní Čermná '
 'by the short road past the brewery, back 13:05 and 15:05. The 16:36 to Letohrad also takes that road as far as Dolní Čermná. The 15:59 from Lanškroun to Jablonné and the '
 '17:41 from Letohrad go by Horní Třešňovec.',
 sim('913', 60, 'Lanškroun – Letohrad, autobusové nádraží, 41 and 39 minutes. Some real buses start or end at Letohrad, OEZ, one stop further. Two buses.',
     leg(LA, LE, 36, core_to=LE, sp=17), leg(LE, LA, 41, notvia=['Horní Třešňovec, kostel'], sp=18)),
 sim('913 Dolní Čermná', 120, 'Lanškroun – Dolní Čermná by Jakubovice, 17 minutes: Lanškroun :36 in even hours, Dolní Čermná :05 in odd hours (12:36, 14:36 and 13:05, 15:05). One bus.',
     leg(LA, DC, '14:36', via=['Lanškroun, pivovar'], notvia=[LE], sp=57), leg(DC, LA, '15:05', via=['Lanškroun, pivovar'], notvia=[LE], sp=58), window=['12:30', '15:30']))

CUR = '934'; TP = 'Třebovice, pila'
line(CUR, [LA, 'Luková, náměstí', TP, CT], 'Hourly Lanškroun – Luková – Damníkov – Třebovice – Česká Třebová: Lanškroun :40 (12:35, 15:35 and 18:35 at :35), Česká Třebová :37. '
 'The 17:35 Česká Třebová – Třebovice, pila and back 17:53 goes by Rybník.',
 sim('934', 120, 'Lanškroun – Česká Třebová, 38 minutes each way: Lanškroun :35 in odd and :40 in even hours (the real minute moves between the two), Česká Třebová :37 every hour. Two buses.',
     leg(LA, CT, ['15:35', '16:40'], sp=19), leg(CT, LA, ['15:37', '16:37'], sp=20)))

CUR = '935'; OP = 'Ostrov, pošta'
line(CUR, [CT, 'Skuhrov, křižovatka', OP, LA], 'Česká Třebová – Skuhrov – Ostrov, pošta, hourly in the early afternoon: Česká Třebová 13:33, 14:33, 16:33, Ostrov 14:06, 15:06, 17:06. '
 'The 18:33 runs on to Lanškroun.',
 sim('935', 60, 'Česká Třebová – Ostrov, pošta, 19 and 20 minutes. One bus.', leg(CT, OP, 33, sp=7), leg(OP, CT, 6, sp=8), window=['13:30', '15:30']))

CUR = '964'; HH, VY = 'Horní Heřmanice, křižovatka', 'Výprachtice, škola'
line(CUR, [LA, VY, HH, 'Orličky, obecní úřad', JA],
 'Two parts. From Lanškroun every two hours through Výprachtice to Horní Heřmanice (Lanškroun 12:21, 14:31, 16:21; Horní Heřmanice 12:56, 15:06, 17:01), with a short trip '
 'to Výprachtice in between (13:36, back 14:06). From Jablonné a loop through Bystřec, Výprachtice and Orličky (12:20 and 14:30; the timetable splits it at Výprachtice), '
 'and trips through Orličky to Výprachtice and back. The 15:30 and 15:46 run Jablonné – Lanškroun.',
 sim('964', 480, 'Lanškroun – Výprachtice – Horní Heřmanice, 32 and 33 minutes, the real 12:21, 14:31, 16:21 out and 12:56, 15:06, 17:01 back. One bus.',
     leg(LA, HH, ['12:21', '14:31', '16:21'], sp=19), leg(HH, LA, ['12:56', '15:06', '17:01'], sp=22)),
 sim('964 Jablonné', 120, 'Jablonné – Bystřec – Výprachtice – Orličky – Jablonné, one loop of 45 minutes, in even hours :30. One bus.',
     leg(JA, VY, '14:30', via=['Bystřec, kostel'], sp=54), leg(VY, JA, sp=29, note='the same bus, no wait'), window=['13:30', '15:30']), anchor='16:00')

CUR = '950'; KO = 'Králíky, autobusová stanice'
line(CUR, [LA, HH, 'Štíty, náměstí', 'Červená Voda, obecní úřad', KR, ZA],
 'Lanškroun – Štíty – Červená Voda – Králíky, hourly in the afternoon: Lanškroun :37, Králíky :22. At Králíky the buses run on as 980 to Žamberk and back '
 '(Lanškroun 12:37, 14:37, 15:37 and Žamberk 13:32, 14:32, 15:32, 17:32), so 950 and 980 are one line. Short trips from Králíky go to Štíty, závod, to Moravský Karlov '
 'and to Červená Voda, and from Lanškroun to Albrechtice.',
 sim('950 + 980', 60, 'Lanškroun :37 – Králíky as 950, on from Králíky :38 to Žamberk as 980, back from Žamberk :32 as 980 and from Králíky :22 on as 950. The bus changes number at '
     'Králíky, autobusová stanice, and stands there 3 or 4 minutes. Four buses, as apart.',
     leg(LA, KR, 37, sp=15), leg8('980', KR, ZA, 38, sp=19, note='the bus runs on as 980'), leg8('980', ZA, KR, 32, sp=16), leg(KR, LA, 22, sp=18, note='the bus runs on as 950'), window=['14:00', '16:00']),
 sim('950 Štíty', 480, 'Králíky – Štíty, závod, the real 12:57 and back 14:03 (also 4:57 and 22:03). One bus.', leg(KR, 'Štíty, závod', '12:57', sp=60), leg('Štíty, závod', KR, '14:03', sp=67)),
 sim('950 Albrechtice', 480, 'Lanškroun – Albrechtice, horní konec, the real 13:47 and back 14:00; Albrechtice, bytovky and horní konec have no other bus. One bus.', leg(LA, 'Albrechtice, horní konec', '13:47', sp=33), leg('Albrechtice, horní konec', LA, '14:00', sp=34)),
 anchor='16:00')
CUR = '980'; DM = 'Dolní Morava, Velká Morava, konečná'
line(CUR, [ZA, 'Pastviny, centrum', 'Mladkov, kostel', KR, DM],
 'Žamberk – Klášterec – Pastviny – Mladkov – Králíky, hourly: Žamberk :32, Králíky :38. On the card of 950: the buses run on to Lanškroun. '
 'Králíky – Dolní Morava: Králíky 12:49 (railway station), 14:23, 15:23, 17:49 (railway station); Dolní Morava 13:18, 14:48, 15:48, 18:18 (on to Žamberk). Its own line.',
 sim('980 Dolní Morava', 480, 'Králíky, autobusová stanice 14:23 and 15:23 to Dolní Morava, Velká Morava (14 minutes), back 14:48 and 15:48 to the Králíky railway station (20 minutes), '
     'then on to the bus station as the 12:49 runs (4 minutes). One bus.',
     leg(KR, DM, ['14:23', '15:23'], sp=40), leg(DM, KZ, ['14:48', '15:48'], sp=41), leg(KZ, KR, sp=38, note='as the 12:49, no wait')))

CUR = '951'
line(CUR, [KZ, KR, 'Hanušovice, železniční stanice'], 'Králíky – Malá Morava – Hanušovice every four hours: Králíky 7:19, 11:19, 15:19, Hanušovice 8:06, 12:06, 16:06.',
 sim('951', 240, 'Králíky, železniční stanice – Hanušovice, 33 and 32 minutes. One bus.', leg(KZ, 'Hanušovice, železniční stanice', '15:19', sp=7), leg('Hanušovice, železniční stanice', KZ, '16:06', sp=8)))

CUR = '953'; HL, DHK = 'Horní Lipka, konečná', 'Dolní Hedeč, klášter'
line(CUR, [KR, HL, DHK], 'Králíky town buses to Horní Lipka and Dolní Hedeč, a few trips a day. In the afternoon one bus runs Králíky 13:43 to Dolní Hedeč, through Králíky to Horní Lipka '
 'and back 14:21; other trips at 12:06, 16:19 and 16:21.',
 sim('953', 240, 'Králíky – Dolní Hedeč 13:43, Dolní Hedeč – Králíky – Horní Lipka 13:53, Horní Lipka – Králíky 14:21. One bus.',
     leg(KR, DHK, '13:43', sp=23), leg(DHK, HL, '13:53', sp=8), leg(HL, KR, '14:21', sp=7)))

CUR = '954'; CV, MK = 'Červená Voda, obecní úřad', 'Moravský Karlov, točna'
line(CUR, [KR, 'Boříkovice, kostel', CV, MK],
 'Králíky – Boříkovice – Červená Voda – Moravský Karlov, a few trips. One bus runs 954 and the short 950 trips Králíky – Červená Voda – Moravský Karlov in turn: '
 'the 12:41 to Červená Voda comes back as 950 at 13:04, the 950 at 13:22 to Moravský Karlov comes back as 954 at 14:31, and the 954 at 15:16 comes back as 950 at 16:01.',
 sim('954 + 950', 240, 'Králíky 12:41 to Červená Voda as 954, back as 950; Králíky 13:22 to Moravský Karlov as 950, back 14:31 by Boříkovice as 954; Králíky 15:16 by Heřmanice '
     'and Boříkovice as 954, back 16:01 as 950. One bus.',
     leg(KR, CV, '12:41', sp=7), leg8('950', CV, KR, '13:04', notvia=['Štíty, náměstí', MK], sp=77, note='the bus runs on as 950'), leg8('950', KR, MK, '13:22', sp=62),
     leg(MK, KR, '14:31', sp=6), leg(KR, MK, '15:16', sp=9), leg8('950', MK, KR, '16:01', sp=75, note='the bus runs on as 950'), window=['12:30', '16:30']))

# ------------------------------------------------------------------------------------------------ Jablonné, Letohrad, Žamberk
CUR = '960'
line(CUR, [JA, 'Mistrovice, tělocvična', LE], 'Jablonné – Mistrovice – Letohrad, hourly: Jablonné :10, Letohrad :32 (13:30 and 14:30 from Letohrad, OEZ). On the card of 963: the buses of 963 run it between their trips.')

CUR = '961'; JM = 'Jamné nad Orlicí, Na brodě'
line(CUR, [JA, JM], 'Jablonné – Jamné nad Orlicí: Jablonné 13:20, 15:20, 16:50, 18:20, Jamné 15 minutes later. Every 90 minutes from 15:20.',
 sim('961', 90, 'Jablonné – Jamné nad Orlicí, Na brodě, 14 and 15 minutes. One bus.', leg(JA, JM, '16:50', sp=15), leg(JM, JA, '17:05', sp=18)))

CUR = '962'; SK = 'Sobkovice, kostel'
line(CUR, [JA, SK, 'Těchonín, kostel'], 'One bus from Jablonné in turn to Sobkovice and back (13:25, 14:20, 15:25, 17:20) and round Těchonín (12:45, 14:50, 15:50, 18:25).',
 sim('962', 120, 'Jablonné – Sobkovice and back in odd hours :25, the loop round Těchonín in even hours :50. One bus.',
     leg(JA, SK, '15:25', sp=20), leg(SK, JA, '15:35', sp=19), leg(JA, JA, '14:50', sp=6)))

CUR = '963'
line(CUR, [ZA, 'Líšnice, prodejna', 'Nekoř, náměstíčko', JA, LE],
 'Hourly Žamberk – Líšnice – Nekoř – Jablonné: Žamberk :35, Jablonné :56. The same buses run 960 to Letohrad in between: each 963 that reaches Jablonné at :02 leaves at :10 as 960 '
 'and is back at :48 for the 963 at :56, in all five afternoon rounds (13:02 – 17:56; the 912 from Lanškroun reaches Jablonné only at 13:15, after the 13:10 has left). So 963 and 960 are one line.',
 sim('963 + 960', 60, 'Žamberk :35 – Jablonné as 963, on from Jablonné :10 to Letohrad as 960, back from Letohrad :32 as 960 and from Jablonné :56 as 963 to Žamberk. The bus changes number '
     'at Jablonné, autobusová stanice. Two buses; apart they would need three.',
     leg(ZA, JA, 35, sp=16), leg8('960', JA, LE, 10, sp=17, note='the bus runs on as 960'), leg8('960', LE, JA, 32, sp=18), leg(JA, ZA, 56, sp=19, note='the bus runs on as 963')))

CUR = '970'
line(CUR, [LE, 'Lukavice, obecní úřad', ZA], 'Every 30 minutes Letohrad – Lukavice – Žamberk: Letohrad :06 and :36, Žamberk :05 and :35. Some early-afternoon buses run by Letohrad, OEZ at other minutes (Žamberk 13:05 and 13:30, OEZ 14:08, Letohrad 14:31).',
 sim('970', 30, 'Letohrad – Žamberk, 17 minutes. Two buses.', leg(LE, ZA, 6, notvia=['Letohrad, OEZ'], sp=41), leg(ZA, LE, 5, notvia=['Letohrad, OEZ'], sp=42)), anchor='15:30')

CUR = '971'; CP, KD = 'České Petrovice, křižovatka', 'Letohrad, kulturní dům'
line(CUR, [LE, 'Nekoř, náměstíčko', 'Klášterec nad Orlicí, škola', CP],
 'Letohrad – Nekoř – Pastviny – Klášterec – České Petrovice. One bus every two hours: České Petrovice 14:34 and 16:34 (the 16:34 ends at Letohrad, autobusové nádraží), Letohrad, kulturní dům 15:30. '
 'Others: Letohrad 12:10 and 18:10 to České Petrovice (back 12:59), 14:35 and 16:35 to Klášterec. The short trip Letohrad 14:00 to Nekoř and back 14:16 by U Lehků is its own line.',
 sim('971', 120, 'Letohrad, kulturní dům – České Petrovice in odd hours :30 (52 minutes), back in even hours :34 to Letohrad, kulturní dům (49 minutes). One bus.',
     leg(KD, CP, '15:30', sp=15), leg(CP, KD, '16:34', core_to=LE, sp=18)),
 sim('971 Nekoř', 480, 'Letohrad 14:00 to Nekoř, náměstíčko through Šedivec (15 minutes), back 14:16 through Nekoř, rozcestí U Lehků (14 minutes). One bus.',
     leg(LE, 'Nekoř, náměstíčko', '14:00', notvia=[CP], sp=11), leg('Nekoř, náměstíčko', LE, '14:16', notvia=[CP], sp=16)))

CUR = '972'; ZH = 'Žampach, Hlavná, točna'
line(CUR, [LE, 'Písečná, vlek', 'Hnátnice, prodejna', US], 'Hourly Letohrad – Písečná – Žampach – Hnátnice – Ústí nad Orlicí: Letohrad :32 from 15:32 (12:42, 13:42, 14:37 before), Ústí :51 (14:46). The 13:41 and 15:36 from Ústí '
 'go round Žampach, Hlavná. Two buses, each its own Simutrans line.',
 sim('972', 120, 'Ústí :51 in even hours, Letohrad :32 in odd hours. One bus.', leg(US, LE, '16:51', notvia=[ZH], sp=20), leg(LE, US, '17:32', sp=21)),
 sim('972 Žampach', 120, 'Ústí :36 in odd hours round Žampach, Hlavná (48 minutes), Letohrad :32 in even hours. One bus.', leg(US, LE, '15:36', via=[ZH], sp=18), leg(LE, US, '16:32', sp=19)), anchor='16:00')

CUR = '973'
line(CUR, [US, 'Lanšperk', LE], 'Ústí nad Orlicí – Černovír – Lanšperk – Letohrad, hourly from 13:41 to 16:01: Ústí :41, Letohrad :59.',
 sim('973', 60, 'Ústí – Letohrad, 20 and 23 minutes. Two buses: the Letohrad 13:59 leaves before the Ústí 13:41 bus arrives.', leg(US, LE, 41, sp=6), leg(LE, US, 59, sp=9), window=['13:30', '15:30']))

CUR = '982'; SL = 'Slatina nad Zdobnicí, škola'
line(CUR, [ZA, 'Česká Rybná, dolní točna', 'Rybná nad Zdobnicí, škola', SL], 'Žamberk – Česká Rybná – Rybná – Slatina nad Zdobnicí, one bus. In the afternoon Žamberk 15:00 to Slatina, back 15:47; '
 'short trips 12:25 (back 12:50 from Záchlumí) and 18:35 (back 19:00 from Česká Rybná).',
 sim('982', 480, 'Žamberk – Hejnice – Česká Rybná – Rybná – Slatina, the real 15:00 and 15:47, 40 and 41 minutes.', leg(ZA, SL, '15:00', sp=13), leg(SL, ZA, '15:47', sp=14)))

CUR = '243'; NR, BO, KK = 'Neratov', 'Bartošovice v Orlických horách, obecní úřad', 'Kunvald, Kampelička'
line(CUR, [NR, BO, KK, 'Žamberk, divadlo'], 'Bartošovice – Kunvald – Žamberk, one bus. In the afternoon: Bartošovice, obecní úřad 13:34 to Kunvald, Kunvald 13:49 back up to Neratov, '
 'Neratov 14:15 to Žamberk, divadlo, Žamberk 15:07 back to Bartošovice, obecní úřad (15:29).',
 sim('243', 480, 'The real afternoon of the bus as one circuit: 13:34, 13:49, 14:15, 15:07. One bus.',
     leg(BO, KK, '13:34', sp=13), leg(KK, NR, '13:49', sp=14), leg(NR, 'Žamberk, divadlo', '14:15', sp=15), leg('Žamberk, divadlo', BO, '15:07', sp=16)))

CUR = '902'; RO, CR = 'Rokytnice v Orlických horách, železniční stanice', 'Česká Rybná, dolní točna'
line(CUR, [UZ, US, ZA, 'Kunvald, Kampelička', RO],
 'Hourly Ústí nad Orlicí – Libchavy – Žamberk – Kunvald – Rokytnice: Ústí, železniční stanice :41, Rokytnice :00. From 15:00 the buses from Rokytnice go round Česká Rybná. '
 'The 16:41 ends at Kunvald, Kampelička and the 17:00 from Rokytnice at the Ústí bus station; the 16:00 and 17:00 skip Žamberk, železniční přejezd.',
 sim('902', 60, 'Ústí nad Orlicí, železniční stanice – Rokytnice v Orlických horách, 71 minutes out, 77 back by Česká Rybná. Three buses.',
     leg(UZ, RO, 41, notvia=[CR], core_to='Kunvald, Kampelička', sp=23), leg(RO, UZ, 0, via=[CR], core_to=US, sp=22)))

# ------------------------------------------------------------------------------------------------ Ústí nad Orlicí, Česká Třebová
CUR = '900'
line(CUR, [CT, 'Dlouhá Třebová, prodejna', US], 'Every 30 minutes Česká Třebová – Dlouhá Třebová – Ústí nad Orlicí: Česká Třebová :02 and :32 until 17:32, Ústí :18 and :48 until 15:48, then 16:23, 16:53, 17:53, 18:53. '
 'The Simutrans line keeps :18 and :48 all day.',
 sim('900', 30, 'Česká Třebová – Ústí nad Orlicí, 36 to 41 minutes. Three buses.', leg(CT, US, 2, sp=61), leg(US, CT, 18, sp=64)), anchor='14:00')

CUR = '903'; BR = 'Brandýs nad Orlicí, železniční stanice'
line(CUR, [US, BR, CZ, VM], 'Ústí nad Orlicí – Sudslava – Brandýs – Choceň – Vysoké Mýto every two hours: Vysoké Mýto :15 and Ústí :17 in even hours. '
 'Ústí 15:17, 16:17 and 17:17 go only to Choceň; the 15:17 runs on there as 940 to Sloupnice, and the 940 from Sloupnice at 15:04 runs on as 903 to Brandýs at 15:32.',
 sim('903', 120, 'Vysoké Mýto – Choceň – Brandýs – Ústí nad Orlicí, 91 and 90 minutes. Two buses.', leg(VM, US, '16:15', sp=16), leg(US, VM, '14:17', core_to=CK, sp=11)))

CUR = '905'; BS = 'Brandýs nad Orlicí, splav'
line(CUR, [US, 'Hrádek, Jednota', BS], 'Ústí nad Orlicí – Hrádek – Svatý Jiří – Brandýs nad Orlicí, splav every two hours: Ústí 12:16 and 14:16, Brandýs 13:04, 15:04 and 17:04 (the 17:04 starts 2 minutes earlier at the Brandýs railway station). Ústí has no 16:16.',
 sim('905', 120, 'Ústí nad Orlicí :16 in even hours to Brandýs nad Orlicí, splav (40 minutes), back :04 in odd hours (39 minutes). One bus.', leg(US, BS, '14:16', sp=7), leg(BS, US, '15:04', sp=6), window=['12:00', '16:00']))

CUR = '920'
line(CUR, [VM, 'Zálší, škola', US], 'Vysoké Mýto – Zálší – Svatý Jiří – Ústí nad Orlicí: Vysoké Mýto 12:20, 14:20, 16:20; Ústí 12:56, 14:51, 16:16. No shorter interval fits the times from Ústí.',
 sim('920', 480, 'Vysoké Mýto – Ústí nad Orlicí, 44 and 41 minutes, the real six afternoon trips. Two buses.',
     leg(VM, US, ['12:20', '14:20', '16:20'], sp=7), leg(US, VM, ['12:56', '14:51', '16:16'], sp=8)))

CUR = '930'
line(CUR, [CT, 'Němčice, transformátor', LI], 'Česká Třebová – Němčice – Litomyšl, one or two buses an hour: Česká Třebová 13:10, 14:13, 14:58 (by Svinná), 15:10, 15:40, 16:10, 17:10, '
 '17:40, 18:10; Litomyšl 13:38, 14:28, 14:58, 15:28, 16:30, 17:08, 17:23, 18:28. The 13:38, 17:08 and 17:23 from Litomyšl are off the pattern. Svinná has only the 14:58 '
 'from Česká Třebová and in the morning 4:43 and 7:00 from Litomyšl; it gets its own line.',
 sim('930', 60, 'Česká Třebová :10, Litomyšl :28, 22 to 25 minutes. Two buses.', leg(CT, LI, 10, notvia=['Česká Třebová, Svinná'], sp=35), leg(LI, CT, 28, notvia=['Česká Třebová, Svinná'], sp=40)),
 sim('930 :40', 120, 'Česká Třebová :40 in odd hours, Litomyšl :58 in even hours. One bus.', leg(CT, LI, '15:40', notvia=['Česká Třebová, Svinná'], sp=37), leg(LI, CT, '14:58', notvia=['Česká Třebová, Svinná'], sp=38)),
 sim('930 Svinná', 480, 'By Svinná, which has no other bus: Česká Třebová 14:58 to Litomyšl, back from Litomyšl at 4:43 (in the game also 12:43 and 20:43). One bus.',
     leg(CT, LI, '14:58', via=['Česká Třebová, Svinná'], sp=33), leg(LI, CT, '4:43', via=['Česká Třebová, Svinná'], sp=6)))

CUR = '931'; KV, RN = 'Kvasiny, Škoda Auto', 'Rychnov nad Kněžnou, nemocnice'
line(CUR, [CT, US, 'Vamberk, náměstí', RN, KV], 'Shift buses Ústí nad Orlicí – Vamberk – Rychnov – Kvasiny, Škoda Auto: Ústí 4:21, 12:26 and 20:26, Kvasiny 6:22, 14:22 and 22:22. '
 'Daytime buses Česká Třebová – Ústí – Rychnov, nemocnice: Česká Třebová 8:22, 13:22, 17:22, Rychnov 10:19, 15:14, 18:44. The 20:26 and 22:22 shift buses go by Doudleby instead of '
 'Záměl, železniční zastávka and Vamberk, sokolovna.',
 sim('931', 480, 'Ústí nad Orlicí 12:26 to Kvasiny, back 14:22; with the repeats at 20:26 / 4:26 and 22:22 / 6:22 the shift times. One bus.',
     leg(US, KV, '12:26', sp=5), leg(KV, US, '14:22', sp=6)),
 sim('931 Česká Třebová', 240, 'Česká Třebová 13:22 and 17:22 to Rychnov nad Kněžnou, nemocnice, back 15:14. One bus.', leg(CT, RN, '13:22', sp=7), leg(RN, CT, '15:14', sp=8)))

CUR = '932'; SLO, RET = 'Sloupnice, autobusová stanice', 'Řetůvka, křižovatka'
line(CUR, [CT, RET, SLO, VM], 'Česká Třebová – Řetová – Sloupnice – Vysoké Mýto every two hours: Česká Třebová :21 and Vysoké Mýto :33 in even hours. In between, Česká Třebová – Řetůvka '
 '(13:20, 15:20, back 13:50, 15:50) and Vysoké Mýto – Sloupnice (13:33, 15:33, back 14:03, 16:03).',
 sim('932', 120, 'Česká Třebová – Vysoké Mýto, 67 and 66 minutes. Two buses.', leg(CT, VM, '14:21', sp=15), leg(VM, CT, '14:33', sp=12)),
 sim('932 Řetůvka', 120, 'Česká Třebová – Řetůvka, křižovatka :20 in odd hours, back :50 (13:20, 15:20 and 13:50, 15:50). One bus.', leg(CT, RET, '15:20', notvia=[SLO], sp=95), leg(RET, CT, '15:50', notvia=[SLO], sp=98), window=['13:00', '17:00']),
 sim('932 Sloupnice', 120, 'Vysoké Mýto – Sloupnice in odd hours :33, back :03 in even hours. One bus.', leg(VM, SLO, '15:33', notvia=[CT], sp=14), leg(SLO, VM, '16:03', notvia=[CT], sp=17)))

CUR = '933'
line(CUR, [LI, 'Kozlov, křižovatka', CT], 'Litomyšl – Pazucha – Kozlov – Česká Třebová every two hours: Litomyšl :20 in even hours (12:35), Česká Třebová :10 in odd hours (13:20).',
 sim('933', 120, 'Litomyšl – Česká Třebová, 36 to 38 minutes. One bus.', leg(LI, CT, '16:20', sp=14), leg(CT, LI, '17:10', sp=17)))

CUR = '991'; HK = 'Hradec Králové, Terminál HD'
line(CUR, [US, 'Vamberk, náměstí', RN, HK], 'Ústí nad Orlicí – Rychnov nad Kněžnou – Kostelec – Hradec Králové, four trips: Ústí 6:00 to Hradec Králové, Hradec Králové 9:30 to Rychnov, '
 'Rychnov 13:15 to Hradec Králové, Hradec Králové 15:05 to Vamberk.',
 sim('991', 480, 'Rychnov nad Kněžnou, nemocnice 13:15 to Hradec Králové, back 15:05 to Vamberk; from Vamberk the bus runs on to Rychnov, nemocnice without passengers. One bus.',
     leg(RN, HK, '13:15', sp=3), leg(HK, 'Vamberk, náměstí', '15:05', sp=2), leg('Vamberk, náměstí', RN, stops=[S('Vamberk, náměstí'), S(RN)], rt=12, note='empty, no stops on the way')))

CUR = '705100'; KS = 'Kerhartice, splav'
line(CUR, [UZ, US, 'Hylváty, Dukla', KS],
 'Town line of Ústí nad Orlicí, two buses all day round the town in opposite directions (railway station – bus station – hospital – Hylváty – railway station), '
 'every half hour or so, and on to Kerhartice. Each bus is its own Simutrans line: its real afternoon from 14:25 to 18:17, repeated every four hours.',
 sim('MHD Ústí nad Orlicí, bus station first', 240, 'Railway station 14:25 and 14:53 round the town by the bus station first; 15:47 round the town and on to Kerhartice, splav; '
     'Kerhartice 16:41 round the town and back to Kerhartice; Kerhartice 17:39 round the town to the railway station (18:17).',
     leg(UZ, UZ, '14:25', via=['Letohradská'], notvia=[KS], sp=27), leg(UZ, UZ, '14:53', via=['hřbitov'], notvia=[KS], sp=29, lay=0), leg(UZ, KS, '15:47', via=['Pod lesem'], sp=31),
     leg(KS, KS, '16:41', sp=33), leg(KS, UZ, '17:39', via=['Kerhartice, Pod lesem', 'nemocnice'], sp=35, stops=path(35), rt=38), window=['14:00', '18:00']),
 sim('MHD Ústí nad Orlicí, Hylváty first', 240, 'Railway station 14:25 and 14:55 round the town by Hylváty first; 15:47 round the town and on to Kerhartice, splav; '
     'Kerhartice 16:41 to the railway station; 17:47 round the town by Hylváty (18:17).',
     leg(UZ, UZ, '14:25', notvia=['Letohradská', 'hřbitov', KS], sp=44), leg(UZ, UZ, '14:55', via=['hřbitov'], notvia=[KS], sp=46, lay=0), leg(UZ, KS, '15:47', notvia=['Pod lesem'], sp=48),
     leg(KS, UZ, '16:41', notvia=['Kerhartice, pošta'], sp=50), leg(UZ, UZ, '17:47', notvia=['Letohradská', 'hřbitov', KS], sp=52), window=['14:00', '18:00']), anchor='16:00')

# ------------------------------------------------------------------------------------------------ Vysoké Mýto, Choceň
CUR = '940'; DZ = 'Voděrady, Džbánov'
line(CUR, [VM, CK, CZ, 'Svatý Jiří, bytovky', US], 'Vysoké Mýto – Choceň – Svatý Jiří – Ústí nad Orlicí: Vysoké Mýto 13:15, 15:15, 18:15, Ústí 15:46, 18:46 (17:26 only to Choceň). '
 'Short trips Choceň – Voděrady – Sloupnice every two hours: Choceň 12:25, 14:25, 16:30, Sloupnice 13:04, 15:04 (the 15:04 ends at the Choceň railway station).',
 sim('940', 180, 'Vysoké Mýto – Ústí nad Orlicí, 49 and 51 minutes: Vysoké Mýto 15:15 and 18:15, Ústí 15:46 and 18:46. Two buses.',
     leg(VM, US, '15:15', sp=11), leg(US, VM, '15:46', sp=8)),
 sim('940 Sloupnice', 120, 'Choceň, kino – Voděrady – Sloupnice :25 in even hours, back :04 in odd hours (12:25, 14:25 and 13:04, 15:04). One bus.', leg(CK, SLO, '14:25', notvia=[VM], sp=25), leg(SLO, CK, '13:04', notvia=[VM], core_to=CZ, sp=26), window=['12:00', '16:00']))

CUR = '943'; KH, BH = 'Kostelecké Horky', 'Borohrádek, autobusová stanice'
line(CUR, [CZ, CK, KH, BH], 'Choceň – Skořenice – Kostelecké Horky (– Borohrádek), one bus: Choceň 12:40 and 16:40 to Kostelecké Horky (back 13:05, 17:05), 15:00 to Borohrádek (back 15:45).',
 sim('943', 240, 'One bus: Choceň 12:40 to Kostelecké Horky and back 13:05, Choceň 15:00 to Borohrádek and back 15:45.',
     leg(CZ, KH, '12:40', sp=7), leg(KH, CZ, '13:05', sp=8), leg(CZ, BH, '15:00', sp=11), leg(BH, CZ, '15:45', sp=12), window=['12:30', '16:30']))

CUR = '922'; NH = 'Nové Hrady, náměstí'
line(CUR, [VM, 'Cerekvice nad Loučnou, hostinec', NH], 'Vysoké Mýto – Cerekvice – Příluka – Nové Hrady: Vysoké Mýto 12:30, 13:45, 15:00, 16:10, 17:30; Nové Hrady 14:33 and 15:40. '
 'One bus runs 13:45, 14:33, 15:00 and 15:40 with one or two minutes at each end; more buses go out than come back. The 13:45 goes by Džbánov, Hrušová and Cerekvice, the 15:00 by Voštice, '
 'Hrušová and Cerekvice, the 12:30 and 17:30 by Džbánov and Javorník, křižovatka, which has no other bus. The same bus also runs the 17:30 and goes back empty.',
 sim('922', 480, 'Vysoké Mýto 13:45 (47 minutes) and 15:00 (38 minutes) to Nové Hrady, back 14:33 and 15:40 by Příluka (25 minutes); Vysoké Mýto 17:30 by Javorník (32 minutes), '
     'back to Vysoké Mýto without passengers. One bus.',
     leg(VM, NH, '13:45', sp=12), leg(NH, VM, '14:33', sp=15), leg(VM, NH, '15:00', sp=14), leg(NH, VM, '15:40', sp=17),
     leg(VM, NH, '17:30', sp=18), leg(NH, VM, stops=[S(NH), S(VM)], rt=25, note='empty, no stops on the way')))

CUR = '923'; PR = 'Proseč, náměstí'; JV = 'Javorník, horní'
line(CUR, [VM, 'Zádolí', NH, PR], 'Vysoké Mýto – Nové Hrady – Proseč about hourly at no fixed minute, on two roads between Vysoké Mýto and Nové Hrady: through Zádolí and Leština '
 '(Vysoké Mýto 13:55, 15:24, 17:15; Proseč 12:50, 14:45, 16:35) or through Džbánov, Javorník and Libecina, Javorníček (Vysoké Mýto 14:45, back from Proseč 15:40 by Zádolí). '
 'Each road is its own Simutrans line. Nové Hrady 13:53 and 16:50 to Vysoké Mýto, 16:05 back, and the short trips Nové Hrady – Proseč are off the pattern.',
 sim('923', 480, 'Through Zádolí: Vysoké Mýto 13:55 and 15:24 to Proseč (44 to 50 minutes), back 14:45 and 16:35 (45 to 49 minutes). Two buses.',
     leg(VM, PR, ['13:55', '15:24'], notvia=[JV], sp=9), leg(PR, VM, ['14:45', '16:35'], notvia=[JV], sp=12)),
 sim('923 Javorník', 480, 'Vysoké Mýto 14:45 through Džbánov, Javorník and Libecina, Javorníček to Proseč (37 minutes), back 15:40 through Zádolí (44 minutes). One bus.',
     leg(VM, PR, '14:45', via=[JV], sp=17), leg(PR, VM, '15:40', notvia=[JV], sp=14)))

CUR = '924'; SKU = 'Skuteč, náměstí'
line(CUR, [VM, 'Řepníky, kulturní dům', 'Luže, autobusová stanice', SKU], 'Vysoké Mýto – Řepníky – Luže – Skuteč, one bus: Vysoké Mýto 12:30 and 14:30, Skuteč 13:20 and 15:30. The 17:15 ends at Luže. In Vysoké Mýto the 12:30 and 13:20 go by Vanice '
 'instead of Lhůta, Knířov and Vanice, náves, which the line takes as the 14:30 and 15:30 do (Vanice is on 925).',
 sim('924', 480, 'Vysoké Mýto – Skuteč, 46 to 50 minutes, the real 12:30, 14:30 out and 13:20, 15:30 back. One bus.', leg(VM, SKU, ['12:30', '14:30'], sp=11), leg(SKU, VM, ['13:20', '15:30'], sp=14)))

CUR = '925'; LU = 'Luže, autobusová stanice'; PO = 'Řepníky, Popovec'
line(CUR, [VM, 'Řepníky, kulturní dům', LU], 'Vysoké Mýto – Domoradice – Řepníky – Luže, one bus: Vysoké Mýto 13:30 and 15:30 (17:35), Luže 14:20 and 16:20, and between them '
 'Vysoké Mýto 14:55 to Řepníky, Popovec and back at once by Svařeň and Vanice (15:10). The 16:45 to Luže is off the pattern.',
 sim('925', 240, 'The bus as in the timetable, one circuit every four hours: Vysoké Mýto 13:30 to Luže (34 minutes), Luže 14:20 back (33), Vysoké Mýto 14:55 to Popovec (15), '
     'back 15:10 by Svařeň (16), Vysoké Mýto 15:30 to Luže, Luže 16:20 back. One bus.',
     leg(VM, LU, '13:30', sp=5), leg(LU, VM, '14:20', sp=10), leg(VM, PO, '14:55', notvia=[LU], sp=7), leg(PO, VM, '15:10', notvia=[LU], sp=6, lay=0),
     leg(VM, LU, '15:30', sp=9), leg(LU, VM, '16:20', sp=12), window=['13:00', '17:00']))

CUR = '926'; SR = 'Týnišťko, náves'
line(CUR, [VM, 'Sruby, střed', CK], 'Vysoké Mýto – Choceň, in the afternoon out on the short road and back by Sruby, Dobříkov and Týnišťko: Vysoké Mýto 14:40, 15:40, 16:15, 17:35, '
 'Choceň 15:07, 16:00, 17:55. Before noon the other way round (Vysoké Mýto 12:40 by Sruby, Choceň 13:25 on the short road). No even interval fits the times.',
 sim('926', 480, 'Vysoké Mýto 14:40, 15:40 and 16:15 to Choceň, kino on the short road (17 minutes), back 15:07, 16:00 and 17:55 by Sruby (39 minutes). Two buses.',
     leg(VM, CK, ['14:40', '15:40', '16:15'], notvia=[SR], sp=13), leg(CK, VM, ['15:07', '16:00', '17:55'], via=[SR], sp=14)))

CUR = '927'; JE = 'Jenišovice, obecní úřad'
line(CUR, [VM, 'Vraclav, náves', JE, LU], 'Vysoké Mýto – Vraclav – Vinary – Jenišovice – Luže, one bus all afternoon: Vysoké Mýto 12:05 and 16:10 to Jenišovice (back 12:45, 16:38), '
 '14:05 to Vraclav (back 14:15), 14:45 and 18:20 to Luže (back 15:30). The line runs to Luže by the road of the 18:20, which also stops at Vysoké Mýto, Domoradice, horní; the 14:45 does not.',
 sim('927', 240, 'Vysoké Mýto 14:45 to Luže, back 15:30; Vysoké Mýto 16:10 to Jenišovice, back 16:38. One bus.',
     leg(VM, LU, '14:45', sp=11), leg(LU, VM, '15:30', sp=10), leg(VM, JE, '16:10', notvia=[LU], sp=9), leg(JE, VM, '16:38', notvia=[LU], sp=12), window=['14:30', '18:30']))

c['lines'] = LINES
c['unmodelled'] = {
 '241': 'One morning trip, Žamberk 7:22 to Rokytnice through Kunvald; every stop is on 902.',
 '866': 'One evening trip, Lanškroun 22:30 to Rychnov na Moravě through Luková and Trpík; its stops are on 934, 860 and on 910 Luková of the Svitavsko sheet (Trpík).',
 '915': 'Two afternoon trips, Lanškroun 14:46 to Bystřec through Horní and Dolní Čermná, back 15:25; every stop is on 913 and 912.'}
c['coverage_exceptions'] = {}
c['owner_checks'] = []
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable, except the two below.'],
 ['in', '925 and 927 Vysoké Mýto – Luže, detour until 30 June 2027', 'The detour timetables are modelled.'],
 ['out', '917 Horní Heřmanice – Cotkytle – Tatenice – Lanškroun and 968 Jablonné – Sobkovice', 'They ended on 12 December 2026. Cotkytle and Strážná are now on 871 (with 870), '
  'the Horní Heřmanice stops on 950 and 964, Sobkovice on 962; Sázava, SZP has no bus any more.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

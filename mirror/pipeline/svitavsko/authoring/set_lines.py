"""The line designs of the Svitavsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 (11 Dec 2026, timetable of Tue 15 Dec 2026); the reasoning is in
method-check-2026-12-11.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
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
def path(sp): return next(t['S'] for t in T[CUR] if t['sp'] == sp)
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        t = next(t for t in T[CUR] if t['sp'] == sp); i = t['S'].index(d['fr']); j = t['S'].index(d['to'], i + 1)
        k.update(stops=t['S'][i:j + 1], rt=t['times'][j] - t['times'][i])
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
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[S(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

# ------------------------------------------------------------------------------------------------ lines from Svitavy
CUR = '036'; SA, SZ, HK = 'Svitavy, autobusové nádraží', 'Svitavy, železniční stanice', 'Terminál HD'
line(CUR, [SZ, 'Litomyšl, autobusové nádraží', 'Vysoké Mýto, autobusové nádraží', 'Holice, autobusové nádraží', HK],
 'Express Svitavy – Litomyšl – Vysoké Mýto – Holice – Hradec Králové, hourly at :05 from both ends. Svitavy has no 16:05 and nothing after 17:05, so the hourly slot there has no real bus at 16:05 and 18:05.',
 sim('036', 60, 'Svitavy, železniční stanice – Hradec Králové, every hour, 108 to 110 minutes.', leg(SZ, HK, 5), leg(HK, SZ, 5)))

CUR = '800'; J, MT = 'Jevíčko, náměstí', 'Moravská Třebová, autobusové nádraží'
line(CUR, [J, 'Městečko Trnávka, kulturní dům', MT, SA],
 'Hourly Jevíčko – Moravská Třebová – Svitavy: Jevíčko :50 (the 14:48 and 15:55 are 2 and 5 minutes off), Svitavy :05. The evening 17:50 ends at Moravská Třebová. One afternoon bus goes to Biskupice, Zálesí and back; three Biskupice stops have no other service.',
 sim('800', 60, 'The whole line, about 64 minutes each way.', leg(J, SA, 50), leg(SA, J, 5)),
 sim('800 Biskupice', 480, 'Jevíčko – Biskupice, Zálesí, the real 15:03 out and 15:14 back. The bus turns in the same minute, as in the timetable.',
     leg(J, 'Biskupice, Zálesí', '15:03', notvia=['Biskupice, lihovar']), leg('Biskupice, Zálesí', J, '15:14', lay=0, notvia=['Biskupice, lihovar'])))

CUR = '801'; LI = 'Litomyšl, autobusové nádraží'
line(CUR, [LI, 'Janov, pošta', SA, SZ],
 'Hourly Svitavy – Janov – Litomyšl. Svitavy, železniční stanice at :12 (14:12, 16:12, 17:12, 18:12). Litomyšl about :20 (15:20 and 16:20; 13:10 and 14:10 are 10 minutes earlier, 17:15 is 5). The 14:35 and 15:35 from Litomyšl and the 13:25 and 15:05 from Svitavy are extra buses off the pattern. The 17:12 skips Strakov.',
 sim('801', 60, 'Svitavy, železniční stanice – Litomyšl through Janov. Some real buses end at the Svitavy bus station; the line runs on to the railway station.',
     leg(LI, SZ, 20, core_to=SA), leg(SZ, LI, 12)))

CUR = '802'; RT = 'Radiměř, točna'
line(CUR, [SA, RT],
 'Three round trips in the afternoon, run by one bus: Svitavy 15:04, 16:35, 18:19 and Radiměř 13:33, 15:43, 17:08. No short interval fits them, so these are typed as they are.',
 sim('802', 480, 'Svitavy – Radiměř, točna, 32 minutes, without the Svitavy railway station, where some real trips also stop. At Radiměř the bus turns in one to four minutes, as in the timetable.',
     leg(RT, SA, ['13:33', '15:43', '17:08'], rt=31, stops=path(12)), leg(SA, RT, ['15:04', '16:35', '18:19'], rt=32, stops=path(11))))

CUR = '803'; KH = 'Kamenná Horka, horní'
line(CUR, [SA, KH], 'Three round trips in the afternoon by one bus: Svitavy 13:05, 15:15, 17:35, back from Kamenná Horka 13:25, 15:35, 17:55.',
 sim('803', 480, 'Svitavy – Kamenná Horka, 18 minutes, two minutes at the far end as in the timetable.', leg(SA, KH, ['13:05', '15:15', '17:35']), leg(KH, SA, ['13:25', '15:35', '17:55'])))

CUR = '804'; BO = 'Bohuňov, náves'
line(CUR, [SA, 'Banín, obecní úřad', 'Vítějeves, zdravotní středisko', BO], 'Two round trips in the afternoon by one bus: Svitavy 14:45 and 17:14, back from Bohuňov 15:44 and 18:14. The 12:49 and the evening trips are off the pattern.',
 sim('804', 480, 'Svitavy – Banín – Vítějeves – Bohuňov, about 40 minutes.', leg(SA, BO, ['14:45', '17:14']), leg(BO, SA, ['15:44', '18:14'])))

CUR = '805'; CT = 'Česká Třebová, Terminál Jana Pernera'
line(CUR, [SA, 'Opatov, obecní úřad', CT], 'About every two hours: Svitavy 15:05 and 17:05, Česká Třebová 14:10, 16:20 and 18:15. One bus.',
 sim('805', 120, 'Svitavy – Opatov – Třebovice – Česká Třebová out, as the 15:05 runs; back through Opatov without Třebovice.', leg(SA, CT, '15:05', stops_via=['Třebovice, u parku']), leg(CT, SA, '16:20')))

CUR = '808'; DV = 'Dětřichov, Víska'
line(CUR, [SA, DV], 'Svitavy 13:35, 14:35, 16:08, 18:05 and Dětřichov 13:01, 14:01, 15:01, 16:34, 18:31, run by one bus that turns at Dětřichov in one minute. Every 90 minutes meets the 14:35 / 15:01 and the 16:08 / 16:34 within 3 minutes; the other trips are off the pattern.',
 sim('808', 90, 'Svitavy – Lačnov – Opatovec – Dětřichov, Víska, 25 minutes.', leg(SA, DV, '16:08'), leg(DV, SA, '16:34')))

CUR = '809'; SV = 'Svojanov, rozcestí'
line(CUR, [SA, 'Rohozná, škola', SV], 'Svitavy 14:39, 16:19, 17:42 and Svojanov 15:27, 16:47, 18:37. Every 180 minutes is within 10 minutes of four of them with one bus; the 16:19 and 16:47 are off the pattern. The 16:47 is the 853 from Březová, which changes number at Svojanov.',
 sim('809', 180, 'Svitavy – Radiměř, obecní úřad – Rohozná – Svojanov, rozcestí, about 43 minutes, by the road of the 14:39 and the 15:27 (not through Banín).', leg(SA, SV, '14:39', stops_via=['Radiměř, obecní úřad']), leg(SV, SA, '15:27', stops_via=['Radiměř, obecní úřad'])))

CUR = '811'
line(CUR, [SA, 'Vendolí, škola', 'Karle, škola', LI],
 'Hourly Svitavy – Vendolí – Karle – Trstěnice – Litomyšl: Svitavy :20, Litomyšl :00, in the early afternoon 5 minutes earlier at both. One afternoon bus (15:15) goes round by Vendolí, točna, some go by Trstěnice, škola; every second bus here takes those roads. The short trips Litomyšl – Čistá (14:15, back 14:27) and Litomyšl – Karle (17:55) are off the pattern.',
 sim('811', 120, 'One line with both ends twice in its schedule, so together every hour. From Svitavy in even hours by Trstěnice, škola, in odd hours by Vendolí, točna; from Litomyšl in odd hours by Trstěnice, škola. Vendolí, točna and Trstěnice, škola have no other bus.',
     leg(SA, LI, '16:20', stops_via=['Trstěnice, škola']), leg(LI, SA, '16:00'),
     leg(SA, LI, '17:20', stops_via=['Vendolí, točna']), leg(LI, SA, '17:00', stops_via=['Trstěnice, škola'])), anchor='16:00')

CUR = '850'; PO, BN = 'Brněnec, Moravská Chrastová, pošta', 'Březová nad Svitavou, náměstí'
line(CUR, [SA, BN, PO], 'The same buses run 850 and 851 (three buses are recorded on both): a bus that goes out as 851 through Pohledy comes back as 850, and one that goes out as 850 comes back as 851. Svitavy 14:34, 15:37, 17:42 on 850 and 13:30, 15:10, 15:32, 16:32 on 851; back from Brněnec 16:18 on 850 and 13:55, 14:45, 16:55 on 851, from the Březová railway station 14:20 and 17:51 on 850. Some real buses change number at Březová (the 13:30, 15:32 and 16:32 end there); here every bus runs on to Brněnec. The 14:34, 15:10, 16:32 and 14:45 are off the pattern.',
 sim('851 + 850', 120, 'Out as 851 through Pohledy, back as 850 straight; the bus changes number at both ends. One bus.', leg8('851', SA, PO, '15:32', core_to=BN, rt=42), leg(PO, SA, '16:18')),
 sim('850 + 851', 120, 'Out as 850 straight, back as 851 through Pohledy; the bus changes number at both ends. One bus.', leg(SA, PO, '15:37'), leg8('851', PO, SA, '16:55')), anchor='15:30')

CUR = '851'
line(CUR, [SA, 'Pohledy, bytovka', BN, PO], 'On the card of 850: the same buses run both, out as one and back as the other.')

CUR = '852'; ST = 'Študlov, točna'
line(CUR, [PO, ST], 'A shuttle of one bus: Brněnec 14:45, 15:45, 18:30 and Študlov 15:00, 16:10. Every three hours at the 15:45 and the 16:10.',
 sim('852', 180, 'Brněnec, Moravská Chrastová – Chrastavec – Študlov, 13 minutes. One real bus each way runs on to Březová, which 850 and 851 serve.', leg(PO, ST, '15:45'), leg(ST, PO, '16:10', core_to=PO)))

CUR = '853'
line(CUR, [BN, 'Bělá nad Svitavou, prodejna', 'Vítějeves, zdravotní středisko', BO], 'Březová 13:15, 14:40, 16:20, 17:30, back from Bohuňov 12:45 and 15:50: more buses go out than come back. Both ends run twice in eight hours, at 14:40 and 17:30 out, 15:50 and 20:45 (the 12:45) back. The 16:20 goes on from Svojanov to Svitavy as 809; once a day, so it has no line of its own.',
 sim('853', 480, 'Březová – Bělá – Banín – Vítějeves – Svojanov – Bohuňov, by the road of the 14:40 (48 minutes); back by the road of the 15:50 (33 minutes).', leg(BN, BO, ['14:40', '17:30'], stops=path(13), rt=48), leg(BO, BN, ['15:50', '20:45'], stops_via=['Banín, obecní úřad'], rt=33)))

CUR = '880'
line(CUR, [SA, 'Koclířov, pošta', MT], 'The same buses run 880 and the Borušov loop 882: a bus from Svitavy goes round the loop at Moravská Třebová and back to Svitavy, every hour of the afternoon (in :41, loop :48 to :16, out :20). Svitavy :03, Moravská Třebová :20; Svitavy has no 17:03, and the 15:05 and 15:22 are 2 minutes later.',
 sim('880 + 882', 60, 'Svitavy – Moravská Třebová as 880, round the loop through Staré Město and Borušov as 882, back to Svitavy as 880. Two buses; two separate lines would need three.', leg(SA, MT, 3), leg8('882', MT, MT, 48), leg(MT, SA, 20)))

CUR = '910'; LA = 'Lanškroun, autobusové nádraží'
line(CUR, [SA, 'Opatov, obecní úřad', LA], 'Two roads between Opatov and Lanškroun. The fast one by Rudoltice: Svitavy 14:05, 15:05, 16:05, 18:05, Lanškroun 13:20, 14:20, 15:20. The one by Anenská Studánka, Damníkov and Luková: Svitavy 13:35 and 15:35 (the 15:35 ends at Anenská Studánka), Lanškroun 12:30, 14:30 and 16:40. Each is its own Simutrans line. From Lanškroun the 15:05, 16:05 and 18:05 from Svitavy run on as line 870 to Moravská Třebová. Wait with this line: 910 + 870 will be drawn as one line on the Orlickoústecko sheet.',
 sim('910', 120, 'By Rudoltice, 35 minutes: Svitavy in even hours, Lanškroun in odd hours. The 15:05 and the 14:20 are off the pattern.', leg(SA, LA, '16:05', notvia=['Anenská Studánka, rozcestí']), leg(LA, SA, '15:20', notvia=['Anenská Studánka, rozcestí'])),
 sim('910 Luková', 120, 'By Anenská Studánka, Trpík and Luková: 45 minutes out as the 13:35, 55 minutes back as the 14:30, which also goes through Damníkov. The 16:40 is 10 minutes off.', leg(SA, LA, '15:35', core_to='Anenská Studánka, rozcestí'), leg(LA, SA, '14:30', via=['Luková, náměstí'], stops_via=['Damníkov, škola'])), anchor='14:30')

# ------------------------------------------------------------------------------------------------ lines from Litomyšl
CUR = '814'; PA, HO, VM = 'Pardubice, Hlavní nádraží', 'Holice, autobusové nádraží', 'Vysoké Mýto, autobusové nádraží'
line(CUR, [LI, VM, HO, PA], 'Three pairs a day Litomyšl – Pardubice, in the afternoon 14:25 from Litomyšl and 15:53 and 17:18 from Pardubice, and short trips Vysoké Mýto – Holice (Vysoké Mýto 12:45 and 17:50, Holice 13:48 and 18:48).',
 sim('814', 480, 'Litomyšl – Pardubice, the real 14:25 and 17:18, 77 to 90 minutes. The 15:53 is off the pattern.', leg(LI, PA, '14:25'), leg(PA, LI, '17:18')),
 sim('814 Holice', 480, 'Vysoké Mýto – Holice, the short trips of one bus: 17:50 and 20:45 (the 12:45) out, 13:48 and 18:48 back.', leg(VM, HO, ['17:50', '20:45'], notvia=[PA]), leg(HO, VM, ['13:48', '18:48'], notvia=[PA])))

CUR = '816'; PR, DE, PZ = 'Proseč, náměstí', 'Desná, obecní úřad', 'Poříčí u Litomyšle'
line(CUR, [LI, 'Dolní Újezd, pošta', PR], 'Hourly Litomyšl – Horní Újezd – Proseč: Proseč :35 (14:45 and 15:40 are 10 and 5 minutes late), Litomyšl about :50 (15:50 and 18:50; 13:45, 15:00, 16:55 and 17:40 are up to 10 minutes off; the 18:50 goes by Desná). Buses that go by Desná instead, short or on to Poříčí and Budislav, are the second line; it also takes the road by Jiříkov and Václavky, which has no other service.',
 sim('816', 60, 'Litomyšl – Horní Újezd – Poříčí – Budislav – Proseč, 35 to 37 minutes.', leg(LI, PR, 50, stops_via=['Horní Újezd, kulturní dům'], rt=35), leg(PR, LI, 35)),
 sim('816 Desná', 120, 'Litomyšl – Desná – Poříčí u Litomyšle as the 15:23, back by Horní Újezd and Václavky as the 15:53.', leg(LI, PZ, '15:23', core_to=DE, stops_via=[DE, 'Dolní Újezd, u Koruny'], rt=22), leg(PZ, LI, '15:53', notvia=['Budislav, hasičská zbrojnice'], stops_via=['Dolní Újezd, Václavky']), window=['14:30', '16:30']))

CUR = '818'; CH = 'Choceň, železniční stanice'
line(CUR, [LI, 'České Heřmanice, náměstí', CH], 'Hourly: Litomyšl :55, Choceň :36. The 18:22 from Litomyšl and the 17:43 from Choceň are off the pattern.',
 sim('818', 60, 'Litomyšl – České Heřmanice – Choceň, železniční stanice, 34 minutes. Two afternoon trips start or end at Choceň, kino.', leg(LI, CH, 55), leg(CH, LI, 36)))

CUR = '819'; NH = 'Nové Hrady, náměstí'
line(CUR, [LI, 'Morašice, obecní úřad', NH], 'Hourly from Litomyšl in the afternoon, :25 in even and :20 in odd hours, by two buses. One comes back from Nové Hrady by the short road through Makov, Haberka (17:20; the 15:25 is 5 minutes off), the other by all the villages (16:32). Each bus is its own Simutrans line. The 14:10 from Nové Hrady is off the pattern.',
 sim('819', 120, 'Litomyšl 15:20 and 17:20 through Újezdec and Suchá Lhota (67 minutes), Nové Hrady 16:32 through Vidlatá Seč (44 minutes).', leg(LI, NH, '17:20', stops_via=['Újezdec', 'Suchá Lhota']), leg(NH, LI, '16:32', notvia=['Makov, Haberka'])),
 sim('819 Haberka', 120, 'Litomyšl 14:25 and 16:25 through Vidlatá Seč (48 minutes), Nové Hrady 17:20 by the short road through Chotovice, Pod Křížkem and Makov, Haberka (28 minutes), past the Litomyšl primary schools as the 15:25.', leg(LI, NH, '16:25'), leg(NH, LI, '17:20', via=['Makov, Haberka'], sp=30)))

CUR = '901'; US, SL, VL = 'Ústí nad Orlicí, autobusové nádraží', 'Sloupnice, autobusová stanice', 'Vlčkov'
line(CUR, [LI, SL, US], 'Hourly Litomyšl – Sloupnice – Ústí nad Orlicí: Ústí nad Orlicí :28 (3 minutes later from 16:31), Litomyšl :41 (within 4 minutes). Every two hours a short bus goes to Vlčkov through Němčice.',
 sim('901', 60, '52 minutes to Litomyšl and 53 back, by the Ústí nad Orlicí hospital and shopping zone as the 13:41 and 14:38; later buses skip them.', leg(US, LI, 28, core_to=SL, rt=52), leg(LI, US, 41, stops_via=['Ústí nad Orlicí, Letohradská'], rt=53)),
 sim('901 Vlčkov', 120, 'Litomyšl – Němčice – Vlčkov, 15 minutes; the bus turns at Vlčkov in the same minute, as in the timetable.', leg(LI, VL, '15:45'), leg(VL, LI, '16:00', lay=0)))

CUR = '921'
line(CUR, [VM, 'Cerekvice nad Loučnou, hostinec', LI], 'Two roads between Cerekvice and Litomyšl. Straight by Řídký: Litomyšl 13:48, 16:18, 18:23, Vysoké Mýto 17:18. Through Nová Sídla and Morašice: Vysoké Mýto 14:35, 15:55, 17:50, Litomyšl 13:19, 15:10, 17:25. Each is its own Simutrans line. The real trips have no repeating minute, so several are off the pattern.',
 sim('921', 120, 'By Řídký, about 30 minutes.', leg(VM, LI, '17:18', via=['Řídký']), leg(LI, VM, '16:18', via=['Řídký'])),
 sim('921 Nová Sídla', 480, 'From Vysoké Mýto at 15:55 and 19:05 by Horky and Nová Sídla (45 minutes), from Litomyšl at 15:10 and 17:25 by Morašice and Nová Sídla (41 minutes); four real trips of one bus. The 14:35 and 17:50 from Vysoké Mýto are off the pattern.', leg(VM, LI, ['15:55', '19:05'], via=['Nová Sídla'], stops=path(31), rt=45), leg(LI, VM, ['15:10', '17:25'], via=['Nová Sídla'], sp=34)))

# ------------------------------------------------------------------------------------------------ lines from Polička
CUR = '824'; PL = 'Polička, autobusová stanice'; KR = 'Horní Újezd, Krásnoves'
line(CUR, [PL, 'Sebranice, obecní úřad', 'Poříčí u Litomyšle', LI], 'The same buses run 824 and 827: a bus that comes to Litomyšl as 824 (13:40, 15:40, 17:25) goes back as 827 (13:45, 15:45, 17:45), and one that comes as 827 goes back as 824. So 824 from Polička is here with 827 back, and 824 from Litomyšl is on the card of 827. Polička 12:50, 14:50, 16:45, 18:55; the 16:45 goes by Horní Újezd, Krásnoves.',
 sim('824 + 827', 240, 'Out as 824, back as 827; the bus changes number at Litomyšl and at Polička. Both ends are twice in its schedule: from Polička at 14:50 through Lubná, Poříčí and Desná, at 16:45 through Krásnoves; from Litomyšl at 15:45 and 17:45 by Flídr. One bus.',
     leg(PL, LI, '14:50', notvia=[KR]), leg8('827', LI, PL, '15:45', sp=30), leg(PL, LI, '16:45', via=[KR]), leg8('827', LI, PL, '17:45', sp=34)))

CUR = '825'
line(CUR, [PL, LI], 'Fast bus Polička – Litomyšl, hourly in the early afternoon: Polička 12:35, 13:35, 14:35, 15:35 and Litomyšl 14:03, 15:03, 16:10. The 13:55 is off the pattern.',
 sim('825', 60, 'Polička – Litomyšl along the main road, 21 minutes, one bus.', leg(PL, LI, 35), leg(LI, PL, 3)))

CUR = '827'; STR = 'Polička, Střítež'
line(CUR, [PL, 'Sebranice, obecní úřad', LI], 'Polička 13:25, 14:05, 15:45, 16:35, 17:40 and Litomyšl about hourly at :45. Between Polička and Široký Důl most buses go by Flídr, some by Střítež. The buses also run 824: 827 from Litomyšl by Flídr (13:45, 15:45, 17:45) is the way back of the line on the card of 824. The 14:15 and 16:55 from Litomyšl and the trip Polička – Široký Důl and back (14:55) are off the pattern.',
 sim('827 + 824', 120, 'Out as 827 by Flídr (Polička 15:45), back as 824 through Desná, Horní Újezd and Lubná (Litomyšl 14:50); the bus changes number at Litomyšl and at Polička. One bus.',
     leg(PL, LI, '15:45', notvia=[STR], sp=29), leg8('824', LI, PL, '14:50', sp=12)),
 sim('827 Střítež', 240, '827 by Střítež: Polička 16:35 (47 minutes), Litomyšl 14:45 (40 minutes).', leg(PL, LI, '16:35', via=[STR], sp=31), leg(LI, PL, '14:45', via=[STR], sp=28), window=['14:40', '16:40']))

CUR = '828'; PM = 'Pomezí, škola'
line(CUR, [PL, 'Květná, hostinec', SA], 'Two buses an hour in the early afternoon: Polička :10 through Pomezí and :40 straight, Svitavy bus station :20 through Pomezí and :55 straight. After 15:30 about half of them run. Every second Pomezí bus starts or ends at the Svitavy railway station; here all of them do.',
 sim('828', 60, 'One line with both ends twice in its schedule: out through Pomezí to the railway station and back straight from the bus station, then out straight and back through Pomezí from the railway station. 3 buses; two separate lines would need 4.',
     leg(PL, SZ, 10, via=[PM], core_to=SA), leg(SA, PL, 55, notvia=[PM]),
     leg(PL, SZ, 40, notvia=[PM], core_to=SA, stops=path(25) + [SZ], rt=27), leg(SZ, PL, knot=SA, knot_at=[20], knot_rt=5, via=[PM])))

CUR = '830'
line(CUR, [PL, 'Proseč, náměstí', 'Chrudim, autobusová stanice', PA, HK], 'Long regional line Polička – Proseč – Chrudim – Pardubice – Hradec Králové, three trips each way a day. The only afternoon one leaves Hradec Králové at 13:25.',
 sim('830', 480, 'Hradec Králové – Polička at the real 13:25 (169 minutes). The way back has no afternoon trip, so it is not timed: the bus leaves Polička when it arrives.', leg(HK, PL, '13:25'), leg(PL, HK)))

CUR = '833'; TE = 'Telecí, Lukásova lípa'
line(CUR, [PL, TE], 'Every two hours: Polička 13:37 and 15:37, Telecí 14:00 and 16:00.', sim('833', 120, 'Polička – Sádek – Telecí, 22 minutes, one minute at the far end as in the timetable.', leg(PL, TE, '15:37'), leg(TE, PL, '16:00')))

CUR = '834'; BM = 'Bystré, městský úřad'
line(CUR, [PL, BM, 'Svojanov, městečko', BO], 'Polička 12:40, 14:40, 16:40; Bohuňov 12:45 and 15:45. Every two hours with one bus, which turns in 3 minutes at Bohuňov as the real one does.',
 sim('834', 120, 'Polička – Jedlová – Bystré – Svojanov – Bohuňov, out through Modřec (62 minutes), back straight as the 15:45 (50 minutes).', leg(PL, BO, '14:40', stops_via=['Polička, Modřec, rybník'], rt=62), leg(BO, PL, '15:45')))

CUR = '835'
line(CUR, [PL, 'Nedvězí, obecní úřad', BM], 'Polička 13:23, 14:53, 16:53 (to Nedvězí), Bystré 13:08, 14:23, 15:23. Every 90 minutes with one bus; the 13:08, the 15:23 and the 16:53 are off the pattern.',
 sim('835', 90, 'Polička – Korouhev – Nedvězí – Bystré, 27 to 29 minutes; one minute at Polička as in the timetable.', leg(PL, BM, '14:53'), leg(BM, PL, '14:23')))

CUR = '839'; RO = 'Rohozná, škola'
line(CUR, [PL, 'Stašov, kostel', RO], 'Polička 14:45, 15:45, 16:45, Rohozná 13:25, 14:25, 15:40, 17:15. Every two hours with one bus; the others are off the pattern. The 15:45 runs on to Bohuňov, where 834 and 804 go.',
 sim('839', 120, 'Polička – Pomezí – Stašov – Rohozná, škola, 29 to 35 minutes.', leg(PL, RO, '16:45'), leg(RO, PL, '15:40')))

CUR = '840'; OL = 'Olešnice, náměstí'
line(CUR, [PL, BM, OL], 'Hourly: Polička :35, at Bystré towards Polička about :07. The 15:35 from Polička and the 17:04 to Polička only run between Polička and Bystré, the 17:35 ends at Trpín; the Simutrans line goes the whole way every hour.',
 sim('840', 60, 'Polička – Jedlová – Bystré – Trpín – Olešnice, 44 minutes; back through Kněževes as the 14:44, about 42 minutes.', leg(PL, OL, 35, core_to=BM), leg(OL, PL, knot=BM, knot_at=[7], knot_rt=23, stops_via=['Olešnice, náměstí', 'Kněževes'], rt=42)))

CUR = '141'; SVR = 'Svratka, autobusová stanice'
line(CUR, [PL, 'Telecí, Lukásova lípa', 'Pustá Rybná, hostinec', SVR], 'Every two hours: Polička 12:37, 14:37, 16:37, Svratka 12:29, 14:27, 16:29. Krásné is served on the way out.',
 sim('141', 120, 'Polička – Telecí – Pustá Rybná – Krásné – Svratka, 56 minutes; back without Krásné as the 16:29, 50 minutes.', leg(PL, SVR, '16:37', sp=16), leg(SVR, PL, '16:29', sp=15)))

# ------------------------------------------------------------------------------------------------ Moravská Třebová, Jevíčko, Městečko Trnávka
CUR = '861'; VO = 'Velké Opatovice, autobusová stanice'; DP = 'Jevíčko, přehrada'
line(CUR, [MT, 'Křenov, pošta', J], 'Hourly Moravská Třebová :35, Jevíčko :48. Between Bělá and Jevíčko some buses go by Velké Opatovice and some by the dam (přehrada); here every second one, each road its own Simutrans line with one bus. Towards Jevíčko they also take in Slatina and Březina, důl Anna, as the 14:40 and the 13:45 do.',
 sim('861 Velké Opatovice', 120, 'Moravská Třebová in odd hours (15:35, 17:35), through Slatina and Velké Opatovice (48 minutes); Jevíčko in even hours (14:48), by Velké Opatovice (40 minutes).', leg(MT, J, '15:35', stops_via=['Slatina, náves', VO]), leg(J, MT, '16:48', stops_via=[VO])),
 sim('861 přehrada', 120, 'Moravská Třebová in even hours (16:35), through Březina, důl Anna and the dam (40 minutes); Jevíčko in odd hours (13:48, 15:48), by the dam (37 minutes).', leg(MT, J, '16:35', stops_via=['Březina, důl Anna', DP]), leg(J, MT, '15:48', stops_via=[DP])))

CUR = '862'; KL = 'Kladky, ZŠ'
line(CUR, [J, 'Vrážné, rozcestí', KL], 'Jevíčko 15:20, 17:15, 18:50, Kladky 16:00 and 19:10: more buses go out than come back. Both ends run every four hours, at the 15:20 and the 16:00. The 13:55 to Víska is off the pattern.',
 sim('862', 240, 'Jevíčko – Chornice – Kladky, out by Hartinkov as the 15:20 (34 minutes), back as the 16:00 (30 minutes).', leg(J, KL, '15:20', stops_via=['Hartinkov']), leg(KL, J, '16:00', stops_via=['Vrážné, náves'])))

CUR = '864'; TR = 'Městečko Trnávka, kulturní dům'
line(CUR, [PO, 'Křenov, pošta', TR, J], 'Brněnec – Křenov – Městečko Trnávka: Brněnec 15:20 and 17:00, Městečko Trnávka 13:25 and 16:15. In the afternoon one bus each way runs through to Jevíčko (Březová 13:30, Jevíčko 14:47); Želivsko, Petrůvka and the Chornice railway station have no other service. The same bus then leaves Brněnec at 15:55 and runs on from Křenov as 861.',
 sim('864', 120, 'Brněnec, Moravská Chrastová – Městečko Trnávka, 33 to 38 minutes, at the real 17:00 and 16:15.', leg(PO, TR, '17:00', notvia=[J]), leg(TR, PO, '16:15', notvia=[J], stops_via=['Městečko Trnávka, Ludvíkov'])),
 sim('864 + 861', 480, 'One real bus: past Brněnec at 13:35 to Jevíčko, back at 14:47, then at 15:55 from Brněnec as 864 to Křenov and on as 861 to Jevíčko. It goes back to Brněnec empty.', leg(PO, J, '13:35'), leg(J, PO, '14:47'), leg(PO, 'Křenov, pošta', '15:55', core_to='Křenov, pošta', sp=16), leg8('861', 'Křenov, pošta', J, sp=3, note='the bus runs on as 861'), leg(J, PO, stops=[S(J), S(PO)], rt=38, note='empty, no stops on the way'), window=['13:00', '17:00']))

CUR = '865'; VLH = 'Vranová Lhota, obecní úřad'
line(CUR, [TR, 'Bezděčí u Trnávky, náves', VLH], 'Městečko Trnávka 14:25, 15:15, 17:15, Vranová Lhota 14:52 and 16:21. Every two hours with one bus. The short trips to Stará Roveň (13:30, back 13:46) are off the pattern.',
 sim('865', 120, 'Out through Bezděčí, Stará Roveň and Bohdalov as the 15:15 (39 minutes), back through Bezděčí as the 16:21 (21 minutes).', leg(TR, VLH, '17:15', stops_via=['Městečko Trnávka, Stará Roveň']), leg(VLH, TR, '16:21', stops_via=['Bezděčí u Trnávky, náves'])), anchor='16:00')

CUR = '881'; NV = 'Kunčina, Nová Ves, točna'
line(CUR, [MT, 'Kunčina, obecní úřad', NV], 'Hourly: Moravská Třebová :50 (3 minutes earlier before 15:00), Nová Ves :08 (3 minutes earlier before 16:00). Nová Ves has no 17:08.',
 sim('881', 60, 'Moravská Třebová – Kunčina – Nová Ves, 17 minutes, one minute at the far end as in the timetable.', leg(MT, NV, 50), leg(NV, MT, 8)))

CUR = '882'
line(CUR, [MT, 'Borušov, točna'], 'On the card of 880: the same buses run both.')

CUR = '883'
line(CUR, [MT, 'Malíkov, náves', TR], 'Moravská Třebová 14:35, 15:50 and 18:35, Městečko Trnávka 13:35 and 15:15, one bus. The 15:50 and the 16:14 back only run to and from Malíkov.',
 sim('883', 480, 'Moravská Třebová – Gruna – Malíkov – Městečko Trnávka, 30 minutes; the real 13:35, 14:35, 15:15 and 15:50.', leg(MT, TR, ['14:35', '15:50'], core_to='Malíkov, náves', rt=30), leg(TR, MT, ['13:35', '15:15'])))

CUR = '884'; ZA, LE = 'Zadní Arnoštov', 'Jevíčko, léčebna'; ZA = 'Jevíčko, Zadní Arnoštov'
line(CUR, [J, LE, ZA], 'One bus from Jevíčko, in the afternoon 14:30 to the sanatorium (léčebna) and 15:30 to Zadní Arnoštov.',
 sim('884', 120, 'One line with Jevíčko twice in its schedule: to the sanatorium and back in even hours, to Zadní Arnoštov and back past the sanatorium in odd hours. At Zadní Arnoštov the bus turns in the same minute, as in the timetable.',
     leg(J, LE, '14:30', notvia=[ZA]), leg(LE, J, '14:40', notvia=[ZA]), leg(J, ZA, '15:30'), leg(ZA, J, '15:38', lay=0)))

# ------------------------------------------------------------------------------------------------ town lines, coach
CUR = '685001'; WHERE = 'One bus runs the three town lines 1, 2 and 3 in turn, all day; it changes number at the bus station.'
line(CUR, [PL, 'Široký Důl, kulturní dům'], WHERE + ' All three are one Simutrans line: 1 at 13:10, 2 at 13:45, 3 at 15:05, 1 at 15:30.',
 sim('MHD Polička 1 + 2 + 3', 480, 'Four loops from the bus station: line 1 at 13:10 and 15:30 (housing estate, Široký Důl, Střítež; 20 minutes), line 2 at 13:45 (round the town; 30 minutes), line 3 at 15:05 (dam and Modřec; 20 minutes). One bus.',
     leg(PL, PL, '13:10'), leg8('685002', PL, PL, '13:45', sp=11), leg8('685003', PL, PL, '15:05', sp=3), leg(PL, PL, '15:30'), window=['13:00', '16:00']))
CUR = '685002'; line(CUR, [PL, 'Polička, Penzion'], 'A loop round the town, in the afternoon at 13:45. ' + WHERE + ' It is on the card of MHD Polička 1.')
CUR = '685003'; line(CUR, [PL, 'Polička, Modřec, rybník'], 'A loop to the dam and Modřec, in the afternoon at 15:05. ' + WHERE + ' It is on the card of MHD Polička 1.')

CUR = '685010'; PZU, NED = 'Litomyšl, Pazucha', 'Litomyšl, Nedošín, točna'
p11, p13, p10, p15, p19 = path(11), path(13), path(10), path(15), path(19)
line(CUR, [LI, NED, PZU], 'One bus runs the whole town line: rings through Nedošín and Lány, a loop through Záhradí, and trips to Pazucha and Trstěnická. The Simutrans line is its real afternoon from 12:15 to 17:32 as one circuit, repeated every six hours.',
 sim('MHD Litomyšl', 360, 'One circuit: bus station 12:15 (Nedošín ring, Záhradí loop, Nedošín ring the other way), 14:15 (Trstěnická, Nedošín ring, Pazucha), Pazucha 15:25 (Nedošín ring), bus station 16:30 (Záhradí loop, Nedošín ring, sports ground). The bus station is passed several times on the way without a time.',
     leg(LI, LI, '12:15', via=['Litomyšl, Kornice'], notvia=['Litomyšl, Lidická', PZU], stops=p11 + p13[1:] + p10[1:], rt=107),
     leg(LI, PZU, '14:15', rt=69),
     leg(PZU, LI, '15:25', stops=p15, rt=45),
     leg(LI, LI, '16:30', via=['Litomyšl, Lidická'], stops=p19, rt=62)))

CUR = '721852'; OM = 'Olomouc, Tržnice plocha'
line(CUR, [OM, MT, SA, LI, HK], 'Coach Olomouc – Svitavy – Litomyšl – Hradec Králové. This timetable has no trip beyond these two cities, although the line is named Veselí nad Moravou – Praha. On workdays Olomouc 7:35 and Hradec Králové 11:40.',
 sim('721852', 480, 'The real 7:35 and 11:40, 165 and 170 minutes, one coach; the afternoon repeats are 15:35 and 19:40.', leg(OM, HK, '7:35'), leg(HK, OM, '11:40'), window=['7:00', '13:00']))

c['lines'] = LINES
c['unmodelled'] = {}
CUR = '818'
c['coverage_exceptions'] = {S('Choceň, kino'): 'A stop in Choceň, five minutes past the railway station, on two afternoon trips of 818 (17:32 and 18:31). Six lines of the neighbouring sheets stop there all afternoon (903, 926, 940, 943, 615 and 222).'}
c['owner_checks'] = [     # 901 (a long detour runs as it is) and 802 (exact beats approximate) are decided by the rules
 ['036', '036 runs every hour from both ends with 4 buses, although Svitavy has no bus at 16:05 and after 17:05.', 'every two hours (Svitavy 13:05, 15:05, 17:05; Hradec Králové 13:05, 15:05, 17:05), 2 buses.']]
c['network_state'] = [
 ['in', '901 Litomyšl – Ústí nad Orlicí, detour until 31 May 2027', 'The detour timetable is modelled; it skips Nedošín and Kornice on the way out of Litomyšl.'],
 ['in', 'Timetables valid from 13 December 2026', 'Every other line runs its regular timetable.'],
 ['out', 'Polička – Praha (680075) and Moravská Třebová – Mohelnice (680885)', 'They run only on Fridays, weekends or Sundays.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

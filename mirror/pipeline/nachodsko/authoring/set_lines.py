"""The line designs of the Náchodsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Redone by hand on 22 Dec 2026 for the timetable of Tue 12 Jan 2027 with the simplified-cards rules (kb/rules/bus-sheets.md): one line = one pair of ends = two rows, a plain
interval where 4 or more trips run each way, the real minutes every 480 otherwise, run-ons marked "přímý vůz" joined where they repeat. The reasoning is in
method-check-2026-12-22.md, every run-on in through-links.tsv. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
Trips are named by number, or 'licence/number' where a line number has several licences. Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None):
    """one real trip: 25, or '662307/3' where the line number has several licences"""
    L = L or CUR; lic, _, n = str(sp).rpartition('/')
    hit = [t for t in T[L] if t['sp'] == int(n) and (not lic or t['lic'] == lic)]
    assert len(hit) == 1, f'{L} trip {sp}: {[(t["lic"], t["sp"]) for t in hit]}'
    return hit[0]
def piece(sp, fr, to, L=None):
    """the stops of one real trip from fr to to (the last call there) and its running time"""
    t = trip(sp, L); f, o = S(fr, L), S(to, L); i = t['S'].index(f); j = len(t['S']) - 1 - t['S'][::-1].index(o)
    assert j > i, f'{L or CUR} trip {sp}: {f} is not before {o}'
    return t['S'][i:j + 1], t['times'][j] - t['times'][i]
def row(fr, to, at, path, L=None, knot=None, core_to=None, lay=2, then=None, first=None, **k):
    """one timed row: leaves fr at the clock time(s) at, on the road and with the running time of the real trip path. knot: the stop where the real trips are read (some of them
    start on the way). first / then = (stops, minutes): more road before the path's first or after its last stop. lay: the shortest turn before it (2 min; less where the real bus does it)."""
    a = S(knot, L) if first else fr
    st, rt = piece(path, first[2] if first else fr, then[2] if then else to, L)
    if first: st, rt = [S(x, L) for x in first[0]] + st, rt + first[1]
    if then: st, rt = st + [S(x, L) for x in then[0]], rt + then[1]
    d = dict(fr=st[0], to=st[-1], stops=st, rt=rt, lay=lay); at = [at] if isinstance(at, str) else at
    assert d['fr'] == S(fr, L) and d['to'] == S(to, L), (CUR, fr, to, st[0], st[-1])
    if knot:
        kn = S(knot, L); t = trip(path, L); base = first[1] if first else 0; f0 = S(first[2], L) if first else d['fr']
        kr = base + t['times'][t['S'].index(kn)] - t['times'][t['S'].index(f0)]
        d.update(knot=kn, knot_rt=kr, knot_at=[hm(lib.tmin(x) + kr) for x in at])
    else: d['at'] = list(at)
    if core_to: d['core_to'] = S(core_to, L)
    if L: d['lines'] = [L]
    for x in ('via', 'notvia'):
        if x in k: k[x] = [S(v, L) for v in k[x]]
    d.update(k); return d
def SCHOOL(st, near, stop):
    """the road st with a call at stop, there and back from the stop near (3 minutes there and back)"""
    i = st.index(S(near)); return st[:i + 1] + [S(stop), S(near)] + st[i + 1:]
def on(L, fr, to, path, note=None):
    """the bus runs straight on as line L with its passengers (marked "přímý vůz" in the timetable): the stop where the number changes gets no time"""
    st, rt = piece(path, fr, to, L)
    return dict(fr=st[0], to=st[-1], stops=st, rt=rt, lines=[L], untimed=True, board=True, note=note or f'numbered {L} from here, the passengers stay on')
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
    assert L not in LINES, L
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

NA, HR, HRZ, PO, BR = 'Náchod, autobusová stanice', 'Hronov, autobusová stanice', 'Hronov, železniční stanice', 'Police nad Metují, autobusová stanice', 'Broumov, železniční stanice'
CK, CKZ, CS, CSZ = 'Červený Kostelec, autobusová stanice', 'Červený Kostelec, železniční stanice', 'Česká Skalice, náměstí', 'Česká Skalice, železniční stanice'
JT, JP, NMR, NMZ, NMN = 'Jaroměř, Terminál HD', 'Jaroměř, pod náměstím', 'Nové Město nad Metují, náměstí Republiky', 'Nové Město nad Metují, železniční stanice', 'Nové Město nad Metují, Náchodská'
HK, TR, MZ, UP = 'Hradec Králové, Terminál HD', 'Trutnov, autobusová stanice', 'Meziměstí, železniční stanice', 'Úpice, most F. L. Riegra'

# ------------------------------------------------------------------------------------------------ Náchod – Hronov – Police – Broumov
CUR = '375'
line(CUR, [NA, HR, PO, 'Police nad Metují, Pěkov, Hony', BR],
 'Náchod – Hronov – Police nad Metují – Broumov once an hour. Together with 305 a bus leaves both ends every 30 minutes, on the minutes of the real buses: Broumov :05 and :35, Náchod :25 and :55. In the afternoon more '
 'buses run out to Broumov than come back (12:00 to 20:00, with 305: 19 out, 13 back), because the buses sleep there. The 13:35 (to Hronov), 13:45 and 14:10 from Náchod have no slot of their own. Simplified: every bus runs the whole way by Velké Poříčí, náměstí and Bezděkov, pohostinství; '
 'some real ones take Krausova and the stop at the Police nad Metují railway station, as 305 does.',
 sim('375', 60, 'Every 60, 3 buses: Broumov :35 to Náchod, 62 minutes; Náchod :25 back, 57 minutes. The half hours between are 305 (Broumov :05, Náchod :55).',
     row(BR, NA, '14:35', 67), row(NA, BR, '14:25', 38)))

CUR = '305'; CM, PR = 'České Meziříčí, Na Vrtáčku', 'Praha, Černý Most'
line(CUR, [PR, HK, 'Nové Město nad Metují, Na Rychtě', NA, PO, BR],
 'Praha, Černý Most – Hradec Králové – Nové Město nad Metují – Náchod – Hronov – Police – Broumov. A bus leaves Hradec Králové for Broumov every hour at :40; in odd hours it comes from Praha, in even hours it goes round by České Meziříčí. Buses run to Praha mostly in the '
 'morning and back in the afternoon. From 12:00 to 20:00 14 buses leave Hradec Králové for Náchod and 7 come back: the others go home to Broumov and Náchod. Three operators share the number: CDS Náchod, P-transport and Transdev. '
 'Simplified: the real buses by České Meziříčí leave Hradec Králové at 14:10, 15:10 and 16:10.',
 sim('305', 120, 'Every 120, 4 buses: Broumov :05 in even hours – Hradec Králové :35 – Praha, Černý Most, 225 minutes; Praha :15 in even hours – Hradec Králové :40 – Broumov, 215 minutes.',
     row(BR, PR, '14:05', 75, core_to=HK, notvia=[CM]), row(PR, BR, '16:15', 2, knot=HK, core_to=NA, notvia=[CM])),
 sim('305 České Meziříčí', 120, 'Every 120, 3 buses: Hradec Králové :40 in even hours by České Meziříčí, Na Vrtáčku and Rohenice, Roheničky – Náchod :55 – Broumov, 130 minutes; Broumov :05 in odd hours – Náchod :15 – by Roheničky and České Meziříčí to Hradec Králové, 145 minutes.',
     row(HK, BR, '16:40', 24, via=[CM], core_to=NA, then=(piece(56, NA, BR)[0][1:], piece(56, NA, BR)[1], NA)),
     row(BR, HK, '15:05', 15, core_to=NA, then=(piece(65, NA, HK)[0][1:], piece(65, NA, HK)[1], NA))))

CUR = '351'; ST, RA, JI = 'Stárkov, náměstí', 'Radvanice, železniční stanice', 'Jívka, Horní Vernéřovice, autobusová stanice'
MLE, CHL, SKJ = 'Stárkov, mlékárna', 'Stárkov, Chlívce, odbočka', 'Jívka, SKJ'
line(CUR, [HRZ, HR, ST, JI, RA],
 'Hronov – Stárkov about once an hour, every second bus on to Jívka and Radvanice. Between Hronov and Stárkov there are two roads, each with a line of its own for the buses that turn at Stárkov, on the real minutes: by Rokytník, Chlívce and Bystré, or by Velký Dřevíč, pošta and Horní Dřevíč. '
 'One bus a day brings people home from the Jívka factory (SKJ), and one runs to Jívka and comes back through Jívka II. In the afternoon one bus goes from Hronov by the ATAS factory to Náchod and straight back to Stárkov.',
 sim('351', 120, 'Every 120, 1 bus: Hronov, railway station :16 in odd hours by Rokytník to Radvanice, railway station, 41 minutes; Radvanice :02 in even hours back the same way, 41 minutes.',
     row(HRZ, RA, '15:16', 39), row(RA, HRZ, '16:02', 52)),
 sim('351 Stárkov', 480, 'Every 480, 1 bus: Stárkov 12:50 by Rokytník to Hronov, railway station, 23 minutes; Hronov, railway station 13:39 (the real 13:42 from the bus station) by ATAS to Náchod and straight back (the real 14:05 from Náchod) by Rokytník to Stárkov, 66 minutes; '
     'Stárkov 14:50 back to Hronov, 23 minutes; Hronov 16:16 by Rokytník to Stárkov, 24 minutes.',
     row(ST, HRZ, '12:50', 10, notvia=[RA, JI], via=[CHL]),
     row(HRZ, ST, '13:39', 12, knot=HR, first=([HRZ], 3, HR), then=(piece(35, NA, ST)[0][1:], piece(35, NA, ST)[1] + 1, NA), core_to=NA, notvia=[JI, MLE]),
     row(ST, HRZ, '14:50', 10, notvia=[RA, JI], via=[CHL]), row(HRZ, ST, '16:16', 39, notvia=[JI, MLE], via=[CHL])),
 sim('351 Horní Dřevíč', 480, 'Every 480, 1 bus: Hronov, railway station 12:16, 16:29 and 18:16 by Velký Dřevíč, pošta and Horní Dřevíč to Stárkov, 19 minutes; Stárkov 12:37 (the real 12:20), 16:50 and 18:37 back the same way, 17 minutes.',
     row(HRZ, ST, ['12:16', '16:29', '18:16'], 5, via=[MLE], notvia=[JI]), row(ST, HRZ, ['12:37', '16:50', '18:37'], 26, notvia=[RA, JI], via=[MLE])),
 sim('351 Jívka', 480, 'Every 480, 1 bus: Hronov, bus station 13:08 (the real 5:08) to Jívka, SKJ, 28 minutes; SKJ 14:10 back to Hronov, railway station, 33 minutes; Hronov, railway station 14:46 to Jívka, Horní Vernéřovice, 29 minutes; back 15:18 through Jívka II to Hronov, bus station, 30 minutes. '
     'The 14:10 is the real 14:02 from Radvanice; 351 has a bus at 14:02 as well, because it runs every two hours, but not by the factory or Horní Dřevíč. The three stops of Jívka II have no other bus.',
     row(HR, SKJ, '13:08', 1), row(SKJ, HRZ, '14:10', 48), row(HRZ, JI, '14:46', 17, notvia=[RA]), row(JI, HR, '15:18', 24, notvia=[RA]), window=['13:00', '16:00']))

CUR = '352'; MC, ZH, AT, VSO = 'Hronov, Malá Čermná', 'Žďárky, hasičská zbrojnice', 'Velké Poříčí, ATAS', 'Vysoká Srbská, obecní úřad'
line(CUR, [HRZ, HR, VSO, ZH, MC, AT],
 'Hronov – Žďárky once an hour with one bus: in odd hours by Vysoká Srbská to Malá Čermná and back the short way, in even hours the short way to Žďárky and back by Vysoká Srbská. '
 'A second line brings people from Vysoká Srbská and Žďárky to the ATAS factory for the 14:00 and the 19:00 shift and takes others back to Hronov. '
 'Malá Čermná is the last stop in Czechia: the trips to Kudowa-Zdrój in Poland (two each way in the morning and at midday, licence 001352) are cut there.',
 sim('352', 120, 'Every 120, 1 bus. Odd hours: Hronov, railway station :17 by Vysoká Srbská to Malá Čermná, 29 minutes; back :47 by Žďárky, 17 minutes. Even hours: :17 to Žďárky, 11 minutes; :30 back by Vysoká Srbská, 25 minutes. '
     'At Malá Čermná the bus turns in a minute, as the real one does.',
     row(HRZ, MC, '15:17', 21, via=[VSO]), row(MC, HRZ, '15:47', 20, lay=1, notvia=[VSO]), row(HRZ, ZH, '16:17', 23, notvia=[VSO]), row(ZH, HRZ, '16:30', 22, via=[VSO], notvia=[MC, AT])),
 sim('352 ATAS', 480, 'Every 480, 1 bus: Hronov, railway station 13:17 by Vysoká Srbská and Malá Čermná to Velké Poříčí, ATAS, 35 minutes; ATAS 14:07 back to Hronov, 10 minutes; Hronov, railway station 18:17 by Vysoká Srbská and Žďárky to ATAS, 29 minutes; '
     'ATAS 18:47 straight on to Hronov, 8 minutes. The 13:17 and the 18:17 leave Hronov together with the bus of 352. A bus of 351 stops at ATAS too, on its way to Náchod.',
     row(HRZ, AT, '13:17', 15, via=[VSO]), row(AT, HRZ, '14:07', 19), row(HRZ, AT, '18:17', 27, via=[VSO]), row(AT, HRZ, '18:47', 33, lay=1), window=['13:15', '19:15']), anchor='15:30')

CUR = '340'
line(CUR, [CKZ, CK, HR, HRZ],
 'Červený Kostelec – Horní Kostelec – Zbečník – Hronov every 30 minutes on the real minutes. The real buses run every 30 minutes from 13:15 to 16:15 and once an hour before and after that; the short trips between the '
 'railway station and the bus station of Červený Kostelec have a bus every 30 minutes too. The 14:17 from the railway station really starts at Luko (14:10) for the factories in Stolín; here 303 and 321 stop there. The 12:17 from Hronov runs on at Červený Kostelec as the 12:40 of 303 to Náchod.',
 sim('340', 30, 'Every 30, 2 buses: Červený Kostelec, railway station :15 and :45 to Hronov, railway station, 25 minutes; Hronov :17 and :47 back, 25 minutes.',
     row(CKZ, HRZ, '15:15', 21, core_to=HR), row(HRZ, CKZ, '15:17', 58, knot=HR)), anchor='15:00')

CUR = '303'; KR = 'Kramolna, rozcestí'
line(CUR, [NA, KR, 'Červený Kostelec, Olešnice, škola', CK],
 'Náchod – Kramolna – Olešnice – Červený Kostelec. Simplified: a bus every 80 minutes; the real ones run about once an hour at no fixed minute. Between Náchod and Kramolna 302 leaves half an hour after it.',
 sim('303', 80, 'Every 80, 1 bus: Náchod 12:50, 14:10, 15:30, 16:50, 18:10, 19:30 to Červený Kostelec, bus station, 32 minutes; Červený Kostelec 12:10, 13:30, 14:50, 16:10, 17:30, 18:50 back, 31 minutes.',
     row(NA, CK, '16:50', 11), row(CK, NA, '16:10', 18)))

CUR = '300'; RT, CE = 'Rtyně v Podkrkonoší, autobusová stanice', 'Zábrodí, Horní Rybníky, Čertovina'
line(CUR, [TR, UP, RT, CK, NA],
 'Trutnov – Úpice – Rtyně – Červený Kostelec – Náchod once an hour, exact. Four more buses leave Náchod in the afternoon and end on the way, at Červený Kostelec (13:50 by Čertovina, 18:35) or Rtyně (14:15, 19:55); none of them comes back. Every six hours a real bus takes '
 'the road by Rtyně, Pančák; here 301 (Trutnovsko) and 341 serve it, and 301 runs Horní Kostelec – Náchod every two hours. Between Horní Radechová and Horní Kostelec one changes at Červený Kostelec. The 18:35 runs on at Červený Kostelec as the 19:00 of 301 to Trutnov.',
 sim('300', 60, 'Every 60, 3 buses: Trutnov, bus station :05 to Náchod, 79 minutes; Náchod :35 back, 80 minutes.', row(TR, NA, '15:05', 25), row(NA, TR, '15:35', 24, notvia=[CE])))

CUR = '302'
line(CUR, [NA, KR, 'Studnice, hostinec', CS],
 'Náchod – Kramolna – Studnice – Česká Skalice. Simplified: a bus every 80 minutes; the real ones run about once an hour at no fixed minute, seven out and five back from 12:00 to 20:00. One trip a day comes from Jaroměř (13:30) '
 'and one goes there (20:20); 306 serves the same stops. Between Náchod and Kramolna 303 leaves 50 minutes after it. Two operators share the number, CDS Náchod and Transdev.',
 sim('302', 80, 'Every 80, 1 bus: Náchod 12:00, 13:20, 14:40, 16:00, 17:20, 18:40 to Česká Skalice, náměstí, 30 minutes; Česká Skalice 12:40, 14:00, 15:20, 16:40, 18:00, 19:20 back, 30 minutes.',
     row(NA, CS, '17:20', '642302/1'), row(CS, NA, '15:20', '642302/26')))

CUR = '306'; VTS = 'Velký Třebešov, škola'
line(CUR, [NA, 'Vysokov, most', CS, 'Jaroměř, Husova', JT],
 'Náchod – Vysokov – Česká Skalice – Jaroměř once an hour, exact, and one more pair in the afternoon peak that leaves out Vysokov: Náchod 14:45, Jaroměř 17:35. The 14:45 also calls at the school of Velký Třebešov, where the real buses stop only in the morning (7:54). '
 'The real 13:53 from Náchod has no slot of its own; it runs on at Jaroměř as the 14:39 of 315 to Hořiněves. '
 'Only three trips, all in the morning, run to or from Hradec Králové. Two operators share the number, Transdev and CDS Náchod.',
 sim('306', 60, 'Every 60, 2 buses: Náchod :10 to Jaroměř, Terminál HD, 45 minutes; Jaroměř :05 back, 45 minutes.', row(NA, JT, '15:10', '662306/15'), row(JT, NA, '16:05', '662306/16')),
 sim('306 peak', 480, 'Every 480, 1 bus: Náchod, bus station 14:45 by Velký Třebešov, škola to Jaroměř, Terminál HD, 43 minutes; Jaroměř 17:35 back, 40 minutes.',
     row(NA, JT, '14:45', '662306/35', notvia=['Vysokov, most'], stops=SCHOOL(piece('662306/35', NA, JT)[0], 'Velký Třebešov, hostinec', VTS), rt=43), row(JT, NA, '17:35', '662306/38', notvia=['Vysokov, most']), window=['14:30', '18:30']))

CUR = '411'; DK = 'Dvůr Králové nad Labem, autobusová stanice'
line(CUR, [NA, CS, 'Chvalkovice, kostel', DK],
 'Náchod – Česká Skalice – Chvalkovice – Dvůr Králové nad Labem, on the timetable for the rebuilding of the Dvůr Králové bus station (the stop stands in Dobrovského street). Two operators run it, BusLine and CDS Náchod. Simplified: a bus every 80 '
 'minutes; the real ones run about once an hour at no fixed minute. Three real trips start or end at the ZOO (Náchod 14:30, ZOO 13:11 and 16:18), which 975, 415 and 462 (Trutnovsko) and 536 (Hradecko · Jičínsko) serve. Out of Náchod half of the real buses call at Česká Skalice, třída T. G. Masaryka instead of the railway station.',
 sim('411', 80, 'Every 80, 2 buses: Náchod 12:20, 13:40, 15:00, 16:20, 17:40, 19:00 to Dvůr Králové, bus station, 57 minutes; Dvůr Králové 12:38, 13:58, 15:18, 16:38, 17:58, 19:18 back, 59 minutes.',
     row(NA, DK, '17:40', '692411/14'), row(DK, NA, '15:18', '692411/17')))

CUR = '382'; KF = 'Náchod, Běloves, Kaufland'
line(CUR, [NA, KF],
 'Náchod – Běloves – Kudowa-Zdrój (Poland) every two hours. The Simutrans line ends at Běloves, Kaufland, the last stop in Czechia; the real bus goes on to Kudowa-Zdrój and is back at Kaufland about 35 minutes later. Two early trips start or end at Bražec, točna, which 381 serves.',
 sim('382', 120, 'Every 120, 1 bus: Náchod, bus station :30 in even hours to Běloves, Kaufland, 9 minutes; Kaufland :15 in odd hours back, 9 minutes.', row(NA, KF, '16:30', 11), row(KF, NA, '15:15', 16)))

# ------------------------------------------------------------------------------------------------ Police nad Metují
CUR = '360'; TN = 'Teplice nad Metují, náměstí'; VL = 'Česká Metuje, Vlásenka'
line(CUR, [PO, 'Česká Metuje, obecní úřad', TN],
 'Police nad Metují – Žďár – Česká Metuje – Teplice nad Metují once an hour, exact. Once a day a bus runs to Česká Metuje, Vlásenka. The 14:22 runs on to Teplice, skály, where 371 stops.',
 sim('360', 60, 'Every 60, 2 buses: Police :20 to Teplice nad Metují, náměstí, 22 minutes; Teplice :18 back, 22 minutes.', row(PO, TN, '15:20', 19), row(TN, PO, '15:18', 20)),
 sim('360 Vlásenka', 480, 'Every 480, 1 bus: Police 13:52 to Česká Metuje, Vlásenka, 14 minutes; back 14:07, 11 minutes. Vlásenka has no other bus. The bus turns in a minute, as the real one does.',
     row(PO, VL, '13:52', 15), row(VL, PO, '14:07', 16, lay=1)))

CUR = '361'; LH, BE, VP = 'Machov, Machovská Lhota', 'Machov, Bělý', 'Velké Petrovice, obecní úřad'
line(CUR, [PO, 'Bezděkov nad Metují, Mýto', 'Machov, náměstí', LH, BE],
 'Police nad Metují – Bezděkov – Machov – Machovská Lhota – Bělý. A bus leaves Police every hour at :20 for all of these: in odd hours it goes from Bělý straight back to Police, in even hours it comes back through Machov and Bezděkov. A second line runs to '
 'Machovská Lhota by Velké Petrovice and Vysoká Srbská, odbočka and comes straight back by Bezděkov; the real 12:15 goes only by Velké Petrovice and the 14:50 only by Vysoká Srbská. Simplified: the real buses take turns less regularly and some skip Bělý.',
 sim('361', 120, 'Every 120, 1 bus: Police :20 in odd hours by Machov and Machovská Lhota to Bělý and straight back, 37 minutes; Police :20 in even hours the same way to Bělý, 28 minutes; Bělý :52 back through Machov and Bezděkov, 23 minutes.',
     row(PO, PO, '15:20', 27, via=[BE], core_to=BE), row(PO, BE, '16:20', 35, core_to='Bezděkov nad Metují, Mýto', notvia=['Police nad Metují, škola', VP, 'Vysoká Srbská, odbočka']),
     row(BE, PO, '16:52', 36, notvia=[VP], knot='Machov, náměstí')),
 sim('361 Velké Petrovice', 480, 'Every 480, 1 bus: Police 12:15, 13:45, 14:50, 15:50 and 18:50 by Velké Petrovice and Vysoká Srbská, odbočka to Machovská Lhota, 25 minutes; back 12:49, 14:19, 15:19, 16:19 and 19:19 by Bezděkov, 20 minutes. '
     'No real bus leaves Police at 15:50 and 18:50; they bring the bus for the 16:19 and the 19:19. '
     'Velké Petrovice, obecní úřad and most and Vysoká Srbská, odbočka have no other bus.',
     row(PO, LH, ['12:15', '13:45', '14:50', '15:50', '18:50'], 21), row(LH, PO, ['12:49', '14:19', '15:19', '16:19', '19:19'], 28, notvia=[BE])), anchor='14:30')

CUR = '363'; SL, HT_ = 'Suchý Důl, Slavný', 'Police nad Metují, Hlavňov, točna'
line(CUR, [PO, HT_, 'Suchý Důl, obecní úřad', SL],
 'Rounds from Police nad Metují by Hlavňov and Suchý Důl once an hour, exact: in even hours by Hlavňov first and on to Slavný, in odd hours the shorter round the other way, without Slavný (the first of these really leaves at 13:50).',
 sim('363', 120, 'Every 120, 1 bus: Police :43 in even hours by Hlavňov and Suchý Důl to Slavný and back, 30 minutes; :43 in odd hours by Suchý Důl and Hlavňov, 20 minutes.',
     row(PO, PO, '14:43', 20, via=[SL], core_to=HT_), row(PO, PO, '15:43', 15, notvia=[SL], core_to=HT_)))

# ------------------------------------------------------------------------------------------------ Broumov
CUR = '371'; AD, OV = 'Adršpach, Horní Adršpach, železniční zastávka', 'Broumov, Olivětín, Veba'
line(CUR, [BR, MZ, TN, AD],
 'Broumov – Meziměstí – Teplice nad Metují once an hour. Every second bus goes on to Adršpach and from there as 408 to Trutnov; passengers stay on. The others run Broumov, Olivětín – Teplice. '
 'Two operators share the number, P-transport and CDS Náchod. The 14:40 to Meziměstí, back 15:00, has no slot of its own; the Teplice trips that start at skály (12:52, 14:58) start at náměstí here, and the other line serves skály.',
 sim('371 + 408', 120, 'Every 120, 3 buses: Broumov, railway station :30 in odd hours as 371 to Adršpach, 64 minutes, straight on as 408 to Trutnov, bus station, 55 minutes; Trutnov :38 in even hours as 408 to Adršpach, 51 minutes, '
     'straight on as 371 to Broumov, 63 minutes. The number changes at Adršpach, Horní Adršpach, železniční zastávka. The real buses leave Broumov at 11:25, 13:30 and 15:25 and Trutnov at 12:35, 14:32 and 16:40.',
     row(BR, AD, '13:30', '641371/41'), on('408', AD, TR, 22), row(TR, AD, '14:38', 25, L='408', core_to='Jívka, Horní Vernéřovice, autobusová stanice', rt=51), on('371', AD, BR, '641371/46'), window=['12:30', '16:30']),
 sim('371 Teplice', 120, 'Every 120, 1 bus: Broumov, Olivětín, Veba :15 in even hours – Broumov, railway station :22 – Teplice nad Metují, náměstí, 45 minutes; Teplice :03 in odd hours back, 45 minutes.',
     row(OV, TN, '16:15', '641371/51', knot=BR, core_to=MZ, notvia=[AD]), row(TN, OV, '17:03', '641371/54', core_to=BR, notvia=[AD])))
CUR = '408'
line(CUR, ['Radvanice, autobusová stanice', TR], 'Trutnov – Radvanice – Jívka – Adršpach. Its card is on Trutnovsko. The buses that run through at Adršpach to Broumov are typed here, on card 371 (line 371 + 408).')

CUR = '372'; BH, OT = 'Božanov, horní', 'Otovice, točna'
line(CUR, [BR, 'Martínkovice, rozcestí', 'Božanov, obecní úřad', BH, OT],
 'Broumov – Martínkovice – Božanov once an hour and Broumov – Otovice every 90 minutes. Simplified: the real buses run at no fixed minute. On the way out every bus goes round by Martínkovice, váha and pod lesem and Božanov, Dům seniorů, '
 'as the 14:35 does; most real trips leave one or both out.',
 sim('372', 60, 'Every 60, 1 bus: Broumov, railway station :08 to Božanov, horní, 29 minutes; Božanov :39 back the direct way, 17 minutes.', row(BR, BH, '14:08', 39, core_to='Božanov, obecní úřad'), row(BH, BR, '16:39', 50)),
 sim('372 Otovice', 90, 'Every 90, 1 bus: Broumov, railway station 12:00, 13:30, 15:00, 16:30, 18:00, 19:30 to Otovice, točna, 10 minutes; back 12:23, 13:53, 15:23, 16:53, 18:23, 19:53, 10 minutes. Otovice has no other bus on workdays.',
     row(BR, OT, '13:30', 41), row(OT, BR, '13:53', 40)))

CUR = '374'; SO = 'Šonov, konečná'
line(CUR, [BR, 'Broumov, Rožmitál, točna', SO],
 'Broumov – Rožmitál – Šonov with one bus. Simplified: every 80 minutes; the real bus makes six rounds from 12:00 to 20:00, about 70 minutes apart.',
 sim('374', 80, 'Every 80, 1 bus: Broumov, railway station 12:10, 13:30, 14:50, 16:10, 17:30, 18:50 to Šonov, konečná, 20 minutes; back 12:32, 13:52, 15:12, 16:32, 17:52, 19:12, 15 minutes.',
     row(BR, SO, '14:50', 15), row(SO, BR, '15:12', 18)))

CUR = '373'; BN = 'Broumov, Benešov, točna'
line(CUR, [BR, BN], 'Broumov – Benešov. Two buses a day go there (Broumov 6:45 and 14:00) and one comes back (6:58).',
 sim('373', 480, 'Every 480, 1 bus: Broumov, railway station 14:00 to Benešov, točna, 9 minutes; back 14:58 (the real 6:58), 10 minutes. Benešov has no other bus.',
     row(BR, BN, '14:00', 9), row(BN, BR, '14:58', 4)))

CUR = '376'; KN, HJ, HT = 'Křinice, konečná', 'Heřmánkovice, odbočka Janovičky', 'Heřmánkovice, točna'
line(CUR, [KN, BR, 'Heřmánkovice, obecní úřad', HT],
 'Křinice – Broumov – Heřmánkovice once an hour. Simplified: one bus runs through Broumov all the time, as the real one does from 15:41; before that two buses share the two villages. Every bus runs to Heřmánkovice, točna, a minute past the Janovičky turn-off '
 'where most real ones turn.',
 sim('376', 60, 'Every 60, 1 bus: Křinice, konečná :41 – Broumov, railway station :55 – Heřmánkovice, točna, 28 minutes; Heřmánkovice :11 – Broumov :25 – Křinice, 28 minutes.',
     row(KN, HT, '15:41', 39, knot=BR, core_to=HJ, then=([HT], 1, HJ)), row(HT, KN, '16:11', 44, knot=HJ, core_to=BR, first=([HT], 1, HJ))))

CUR = '364'; RU, VI, STA = 'Meziměstí, Ruprechtice, točna', 'Meziměstí, Vižňov, konečná', 'Meziměstí, Starostín'
line(CUR, [BR, 'Hynčice, železniční zastávka', MZ, RU],
 'Meziměstí – Ruprechtice and Meziměstí – Vižňov (366) with one bus in turn, as the real times allow, and one trip a day from Broumov by Hynčice to Ruprechtice and back. Simplified: every 90 minutes to each village; the real bus runs at no fixed minute. '
 'After Vižňov the bus also goes to Starostín and back, where the real 366 calls once a day (7:14). The 13:45 from Broumov really goes on from Ruprechtice to Meziměstí, and the bus back to Broumov is another one.',
 sim('364 + 366', 90, 'Every 90, 1 bus: Meziměstí, railway station 12:25, 13:55, 15:25, 16:55, 18:25 as 364 to Ruprechtice, 9 minutes, back 9 minutes; 12:50, 14:20, 15:50, 17:20, 18:50 as 366 to Vižňov, 8 minutes, back through Meziměstí to Starostín and to Meziměstí again, 12 minutes. '
     'The number changes at Meziměstí; everyone gets off there.',
     row(MZ, RU, '15:25', 15), row(RU, MZ, '15:36', 18), row(MZ, VI, '15:50', 15, L='366', note='as 366'), row(VI, MZ, '16:00', 14, L='366', note='as 366', stops=piece(14, VI, MZ, '366')[0] + [S(STA, '366'), MZ], rt=12)),
 sim('364 Broumov', 480, 'Every 480, 1 bus: Broumov, railway station 13:45 by Olivětín and Hynčice to Ruprechtice, 33 minutes; back 14:20 (the real 14:00), 22 minutes. Hynčice has no other bus in the afternoon.',
     row(BR, RU, '13:45', 13), row(RU, BR, '14:20', 14), window=['13:15', '15:15']))
CUR = '366'
line(CUR, [MZ, VI], 'Meziměstí – Vižňov every 90 minutes. On the card of 364: one bus runs 364 and 366 in turn from Meziměstí. The bus also goes to Starostín, where the real one calls at 7:14.')

# ------------------------------------------------------------------------------------------------ Červený Kostelec, Česká Skalice
CUR = '321'; HO = 'Hořičky, náměstí'
line(CUR, [CK, 'Červená Hora, kaplička', HO],
 'Červený Kostelec – Červená Hora – Slatina nad Úpou – Hořičky once an hour with one bus, on the real minutes; the real bus leaves some hours out.',
 sim('321', 60, 'Every 60, 1 bus: Červený Kostelec, bus station :35 to Hořičky, 24 minutes; Hořičky :01 back, 24 minutes.',
     row(CK, HO, '15:35', 11), row(HO, CK, '16:01', 14)))

CUR = '320'; ZE = 'Žernov'
line(CUR, [CS, 'Studnice, hostinec', ZE, 'Červená Hora, kaplička', CK],
 'Rounds from Česká Skalice by Studnice, Červená Hora and Žernov, exact: in even hours by Studnice first, in odd hours by Žernov first. A second line runs through between Červený Kostelec and Česká Skalice by Žernov, on the real minutes.',
 sim('320', 120, 'Every 120, 1 bus: Česká Skalice, náměstí :36 in even hours round by Studnice first, 37 minutes; :37 in odd hours round by Žernov first, 38 minutes.',
     row(CS, CS, '14:36', 8, core_to='Studnice, hostinec'), row(CS, CS, '15:37', 13, core_to='Červená Hora, kaplička', notvia=[CK])),
 sim('320 Červený Kostelec', 480, 'Every 480, 1 bus: Červený Kostelec, bus station 13:30 and 17:10 by Červená Hora and Žernov to Česká Skalice, náměstí, 22 minutes; back 13:55 and 17:35, 21 minutes. No real bus leaves Červený Kostelec at 17:10; it brings the bus for the 17:35.',
     row(CK, CS, ['13:30', '17:10'], 10), row(CS, CK, ['13:55', '17:35'], 11), window=['13:15', '18:00']))

CUR = '421'; MA, VET, POH = 'Maršov u Úpice, garáž', 'Vestec, Větrník', 'Vestec, odbočka Pohodlí'
line(CUR, [UP, 'Havlovice, obecní úřad', HO, CS, CSZ],
 'Úpice – Havlovice – Hořičky – Česká Skalice once an hour, exact, on two lines: between Hořičky and Česká Skalice one goes by Lhota pod Hořičkami, the other by Lhota pod Hořičkami, Světlá. The short trips Česká Skalice – Hořičky (15:00, back 15:15) have no '
 'slot of their own. The trips Úpice – Maršov u Úpice run on to and from Trutnov as 301: line 301 + 421 (Trutnovsko); the real 18:37 from Úpice goes round by Maršov on its way to Hořičky, and so do the 14:35 and the 18:35 here. The 12:35 from Úpice runs on at Česká Skalice as the 13:20 of 307 to Nové Město.',
 sim('421', 240, 'Every 240, 1 bus: Úpice, most F. L. Riegra 12:35 and 16:35 by Lhota pod Hořičkami to Česká Skalice, railway station, 44 minutes; Úpice 14:35 and 18:35 round by Maršov u Úpice and then the same way, 51 minutes; Česká Skalice 13:37, 15:37, 17:37 and 19:37 back by Lhota pod Hořičkami, 48 minutes.',
     row(UP, CSZ, '16:35', 39, via=[VET], notvia=[MA], core_to=CS), row(CSZ, UP, '13:37', 40, via=[VET], notvia=[MA]),
     row(UP, CSZ, '18:35', 41, via=[MA], core_to=CS, then=(piece(39, HO, CSZ)[0][1:], piece(39, HO, CSZ)[1], HO)), row(CSZ, UP, '15:37', 40, via=[VET], notvia=[MA])),
 sim('421 Světlá', 120, 'Every 120, 1 bus: Úpice, most F. L. Riegra :35 in odd hours by Mezilečí and Světlá to Česká Skalice, railway station, 44 minutes; Česká Skalice :37 in even hours back by Světlá and Mezilečí, 48 minutes.',
     row(UP, CSZ, '15:35', 33, via=[POH], core_to=CS), row(CSZ, UP, '16:37', 44, via=[POH], notvia=[MA])))

# ------------------------------------------------------------------------------------------------ Nové Město nad Metují
CUR = '308'; NH, BL = 'Nový Hrádek, náměstí', 'Slavoňov, Blažkov, rozcestí'
line(CUR, [NA, 'Náchod, Lipí', NH, 'Slavoňov, střed', NMR],
 'Náchod – Lipí – Česká Čermná – Nový Hrádek – Slavoňov – Nové Město nad Metují once an hour, exact. Six real trips from Náchod end at Nový Hrádek or Česká Čermná; here every bus runs to Nové Město. At Nový Hrádek the 13:20 from Náchod runs on as the 13:55 of 332 to '
 'Nové Město and the 14:50 as the 15:26 of 262 to Dobruška. Two short trips (Slavoňov, Blažkov, rozcestí 13:58 and 15:58) have no slot of their own. Two operators share the number, Transdev and CDS Náchod.',
 sim('308', 60, 'Every 60, 3 buses: Náchod, bus station :20 to Nové Město, railway station, 56 minutes; Nové Město :43 back, 57 minutes.', row(NA, NMZ, '15:20', 36, core_to='Česká Čermná'), row(NMZ, NA, '15:43', 15, knot=NH)))

CUR = '332'; DO = 'Dobřany'
line(CUR, [NMZ, 'Mezilesí, hostinec', 'Slavoňov, střed', 'Janov', DO],
 'Nové Město nad Metují – Libchyně – Mezilesí – Slavoňov – Janov – Dobřany. Simplified: every bus runs to Dobřany; the real ones turn at Slavoňov (13:32, 15:32, 18:45), Janov (16:35) or Dobřany (14:28), and one comes from Nový Hrádek (13:55).',
 sim('332', 90, 'Every 90, 1 bus: Nové Město, railway station 12:02, 13:32, 15:02, 16:32, 18:02, 19:32 to Dobřany, 43 minutes; Dobřany 12:48, 14:18, 15:48, 17:18, 18:48 back, 38 minutes.',
     row(NMZ, DO, '13:32', 15, core_to='Mezilesí, hostinec'), row(DO, NMZ, '15:48', 16, knot='Slavoňov, střed')))

CUR = '330'; ZV = 'Rychnovek, Zvole, náves'
line(CUR, [NMR, 'Nahořany, Městec', 'Velká Jesenice, škola', ZV, JP, JT],
 'Nové Město – Nahořany – Velká Jesenice – Jaroměř. The buses every two hours (Jaroměř :30, Nové Město :50 in even hours) run on at Jaroměř as 313 to and from Dobruška; that line, 313 + 330, is on card 313 (Rychnovsko). Here are the other trips: '
 'one more pair at midday, exact, and the buses to Rychnovek and Zvole. The 13:40 from Jaroměř runs on at Nové Město, Náchodská as the 14:28 of 332 to Dobřany; here it goes on only to náměstí Republiky. The 16:10 from Zvole runs on at Jaroměř as 313 to Jasenná. '
 'At Jaroměř, pod náměstím the 18:06 of 112 to Hradec Králové meets the 17:55 from Zvole; really it is the same bus.',
 sim('330', 480, 'Every 480, 2 buses: Jaroměř, Terminál HD 13:40 past the schools and by Zvole to Nové Město, Náchodská and on to náměstí Republiky, 56 minutes; Nové Město, náměstí Republiky 14:02 to Jaroměř, 38 minutes. The two buses pass each other on the way.',
     row(JT, NMR, '13:40', 2, core_to=NMN, then=(['Nové Město nad Metují, Slza', NMZ, 'Nové Město nad Metují, Na Rychtě', NMR], 10, NMN)),
     row(NMR, JT, '14:02', 5, core_to='Jaroměř, Husova', then=(['Jaroměř, Na Špici', JT], 5, 'Jaroměř, Husova')), window=['13:30', '15:30']),
 sim('330 Zvole', 480, 'Every 480, 1 bus: Jaroměř, Terminál HD 15:50 and 17:32 to Rychnovek, Zvole, 14 minutes; back 16:10 and 17:55, 14 minutes. No other line serves Zvole.',
     row(JT, ZV, ['15:50', '17:32'], 26, notvia=['Velká Jesenice, škola']), row(ZV, JT, ['16:10', '17:55'], 27, core_to=JP, then=(['Jaroměř, Husova', 'Jaroměř, Na Špici', JT], 5, JP)), window=['15:30', '18:30']), anchor='15:30')

CUR = '307'
line(CUR, [CS, 'Provodov-Šonov, Šonov, obecní úřad', NMR], 'Česká Skalice – Provodov-Šonov – Nové Město nad Metují: Česká Skalice 13:20 and 15:25, Nové Město 14:12. On the card of 333, whose buses run them. Two operators share the number, CDS Náchod and Transdev.')

CUR = '333'; RK = 'Říkov, kaple'
line(CUR, [CS, 'Velká Jesenice, škola', NMR],
 'Česká Skalice – Říkov – Velká Jesenice – Nové Město nad Metují, together with 307, which takes the road by Provodov-Šonov: four buses each way in the afternoon on the two roads. Two operators share both numbers, CDS Náchod and Transdev. '
 'The numbers change at Nové Město and at Česká Skalice, where everyone gets off. After the 15:35 the bus also goes to Papírny and back, where one real bus ends in the morning (7:47). The 13:40 from Česká Skalice runs on at Nové Město as the 14:15 of 267 to Dobruška.',
 sim('333 + 307', 480, 'Every 480, 1 bus: Česká Skalice, náměstí 13:20 and 15:25 as 307 by Provodov-Šonov to Nové Město, náměstí Republiky, 24 minutes; 13:47 and 15:52 as 333 by Velká Jesenice and Říkov back, 32 minutes.',
     row(CS, NMR, ['13:20', '15:25'], '642307/7', L='307', note='as 307'), row(NMR, CS, ['13:47', '15:52'], '642333/9')),
 sim('333 Říkov', 480, 'Every 480, 1 bus: Česká Skalice, railway station 13:40 by Říkov, kaple to Nové Město, 40 minutes; 14:25 as 307 by Provodov-Šonov back (the real 14:12), 27 minutes; Česká Skalice 15:35 to Nové Město, Papírny and back to náměstí, 50 minutes; '
     'Nové Město 17:45 as 333 back, 37 minutes.',
     row(CSZ, NMR, '13:40', '642333/12', core_to='Velká Jesenice, škola', via=[RK]), row(NMR, CSZ, '14:25', '662307/4', L='307', note='as 307', core_to=CS, then=([CSZ], 2, CS)),
     row(CSZ, NMR, '15:35', '642333/12', core_to='Velká Jesenice, škola', via=[RK], then=(['Nové Město nad Metují, Papírny', NMR], 10, NMR)), row(NMR, CSZ, '17:45', '642333/11', core_to=CS), window=['13:15', '18:15']), anchor='14:00')

CUR = '334'; AM = 'Nové Město nad Metují, AMMANN'
line(CUR, [NA, 'Provodov-Šonov, Šonov, obecní úřad', NMR],
 'Náchod – Provodov-Šonov – Nové Město nad Metují. One pair serves the AMMANN factory at the change of shifts. Simplified: a bus every two hours stands for the other two pairs (Náchod 14:12 and 18:15, Nové Město 13:00 and 19:15), within a quarter of an hour of each. '
 'The fast road Náchod – Nové Město has 305 once an hour. Two operators share the number, Transdev and CDS Náchod.',
 sim('334', 120, 'Every 120, 1 bus: Náchod, bus station :12 in even hours to Nové Město, náměstí Republiky, 33 minutes; Nové Město :15 in odd hours back, 30 minutes.',
     row(NA, NMR, '14:12', '662334/5', notvia=[AM], core_to='Provodov-Šonov, Šonov, obecní úřad'), row(NMR, NA, '19:15', '662334/12', notvia=[AM])),
 sim('334 AMMANN', 480, 'Every 480, 1 bus: Náchod, bus station 13:15 by Provodov-Šonov and AMMANN to Nové Město, Náchodská, 37 minutes; back 14:05 by AMMANN and the direct road, 20 minutes.',
     row(NA, NMN, '13:15', '662334/9', via=[AM]), row(NMN, NA, '14:05', '662334/14', via=[AM])), anchor='14:30')

CUR = '336'; PR_, SOK = 'Přibyslav', 'Nové Město nad Metují, sokolovna'
line(CUR, [NMZ, SOK, PR_],
 'Nové Město nad Metují – Přibyslav, two trips each way in the afternoon, exact. The first really starts at Náchodská (13:49) and ends at náměstí Republiky (14:10), from where the bus runs on as the 14:11 of 337 to Dobruška.',
 sim('336', 480, 'Every 480, 1 bus: Nové Město, railway station 13:51 and 15:08 to Přibyslav, 11 minutes; back 14:03 and 15:20, 8 minutes. The bus turns at Přibyslav in a minute, as the real one does.',
     row(NMZ, PR_, ['13:51', '15:08'], 5), row(PR_, NMZ, ['14:03', '15:20'], 6, lay=1, core_to=SOK)), anchor='14:15')

CUR = '337'; DB, KM = 'Dobruška, autobusová stanice', 'Nové Město nad Metují, Krčín, most'
line(CUR, [NMR, KM, 'Bohuslavice, ZEPO', DB],
 'Nové Město nad Metují – Krčín – Vršovka – Bohuslavice – Dobruška. Simplified: every 90 minutes, always by Vršovka on the way out; the real buses make five trips each way from 12:00 to 20:00 at no fixed minute and three of the five out go by Vršovka. '
 'The 14:41 from Dobruška goes round by Opočno, which 313 serves (Rychnovsko). The 13:13 from Dobruška runs on at Nové Město as the 13:43 of 308 to Náchod, and the 14:10 as the 14:33 of 331 to Deštné.',
 sim('337', 90, 'Every 90, 1 bus: Nové Město, náměstí Republiky 12:10, 13:40, 15:10, 16:40, 18:10, 19:40 to Dobruška, bus station, 30 minutes; Dobruška 13:00, 14:30, 16:00, 17:30, 19:00 back, 25 minutes.',
     row(NMR, DB, '15:10', 15, core_to='Bohuslavice, ZEPO', knot=NMZ), row(DB, NMR, '17:30', 12, core_to=KM)))

# ------------------------------------------------------------------------------------------------ Jaroměř
CUR = '312'; DU, ZA, RTO, SCH, UZ = 'Dubenec, hostinec', 'Zaloňov, obecní úřad', 'Zaloňov, Rtyně, obec', 'Jaroměř, poliklinika', 'Zaloňov, Horní Dolce, u zahrádek'
line(CUR, [JT, 'Velichovky, točna', DU],
 'Jaroměř – Velichovky – Dubenec once an hour on two roads: by Zaloňov and Litíč, or the straight one by Velichovky, lázně. At Dubenec the buses turn and go straight back with their passengers. Simplified: the buses leave up to an hour from the real minutes; '
 'two of the real trips turn at Velichovky and one at Hustířany, and every bus runs to Dubenec here. The 13:23 runs on at Hustířany as the 13:54 of 315 to Hořiněves.',
 sim('312 Zaloňov', 240, 'Every 240, 1 bus: Jaroměř, Terminál HD 12:27 and 16:27 past the schools and by Zaloňov to Dubenec, 35 minutes, back 13:04 and 17:04 by Zaloňov, 42 minutes; Jaroměř 14:24 and 18:24 by Zaloňov, Rtyně to Dubenec, 41 minutes, '
     'back 15:07 and 19:07 the straight road, 26 minutes.',
     row(JT, DU, '12:27', 15, via=[ZA], notvia=[RTO]), row(DU, JT, '13:04', 14, via=[ZA]), row(JT, DU, '14:24', 25, via=[RTO]), row(DU, JT, '15:07', 26, notvia=[ZA]), window=['12:00', '16:00']),
 sim('312', 120, 'Every 120, 1 bus: Jaroměř, Terminál HD :30 in odd hours by the straight road to Dubenec, 26 minutes; Dubenec :19 in even hours back, 26 minutes.',
     row(JT, DU, '17:30', 29, notvia=[ZA], core_to='Velichovky, točna'), row(DU, JT, '16:19', 26, notvia=[ZA])), anchor='15:30')

CUR = '314'; HA, HOS = 'Chvalkovice, HARTMANN-RICO', 'Chvalkovice, hostinec'
line(CUR, [JT, JP, HO, HA],
 'Jaroměř – Heřmanice – Chvalkovice – Hořičky every two hours, exact, and one bus from Hořičky to the HARTMANN-RICO factory at the change of shifts. Back in Hořičky it goes on at 14:00 by Svinišťany to Jaroměř, where the real bus runs on as the 14:24 of 313 to České Meziříčí (Rychnovsko).',
 sim('314', 120, 'Every 120, 1 bus: Jaroměř, Terminál HD :25 in even hours to Hořičky, 32 minutes; Hořičky :00 in odd hours back, 38 minutes.', row(JT, HO, '16:25', 17), row(HO, JT, '15:00', 16, core_to=JP)),
 sim('314 HARTMANN', 480, 'Every 480, 1 bus: Hořičky 13:00 to Chvalkovice, HARTMANN-RICO, 15 minutes; back 13:41, 18 minutes; Hořičky 14:00 by Svinišťany to Jaroměř, pod náměstím, 24 minutes; Jaroměř, pod náměstím 18:35 by Heřmanice back to Hořičky, 27 minutes. '
     'At 14:00 the bus turns in a minute, as the real one does. The 18:35 leaves 5 minutes after the bus of the line 314; it brings this one back. Real buses (411 and 314) run to the factory at the other changes of shifts too.',
     row(HO, HA, '13:00', 2), row(HA, HO, '13:41', 1), row(HO, JP, '14:00', 14, lay=1, via=['Dolany, Svinišťany']), row(JP, HO, '18:35', 19), window=['12:45', '14:45']))

CUR = '316'; ME = 'Nahořany, Městec'
line(CUR, [JP, 'Jaroměř, Josefov, letiště', 'Jasenná, rozcestí', ME],
 'Jaroměř – Josefov – Starý Ples – Jasenná – Slavětín nad Metují – Nahořany, Městec every two hours with one bus. From Městec the minutes are exact. Simplified: the real bus takes a different part of the road each time (some trips start at Jasenná or Josefov or end there); '
 'here every bus runs the whole way.',
 sim('316', 120, 'Every 120, 1 bus: Jaroměř, pod náměstím :15 in even hours by Starý Ples and Jasenná, točna to Městec, 49 minutes; Městec :11 in odd hours back, 32 minutes.',
     row(JP, ME, '18:15', 9, core_to='Šestajovice'), row(ME, JP, '13:11', 8, core_to='Jasenná, rozcestí', then=(['Jaroměř, Husova', JP], 3, 'Jaroměř, Svatopluka Čecha'))))

CUR = '341'
line(CUR, [CK, CKZ, RT],
 'Rounds from Červený Kostelec by the railway station, Rtyně v Podkrkonoší, Pančák and Kampelička and back by Horní Kostelec, three a day, exact. The 16:55 really starts at the railway station. 301 (Trutnovsko) runs the Pančák road both ways every two hours.',
 sim('341', 480, 'Every 480, 1 bus: Červený Kostelec, bus station 14:51, 16:51 and 18:51 past the railway station (4 minutes later) round by Rtyně and back, 26 minutes.',
     row(CK, CK, ['14:51', '16:51', '18:51'], 2, knot=CKZ, core_to=RT)), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Náchod town lines
CUR = '381'; PV, SK, BC = 'Náchod, Pavlišov, točna', 'Náchod, Staré Město, Skalka', 'Náchod, Bražec, točna'
line(CUR, [NA, PV, BC],
 'Town line of Náchod: Pavlišov – bus station – Branka – Bražec – bus station – Pavlišov. Simplified: one bus makes the same round every 80 minutes; the real one goes to Skalka once and several times only to the bus station. '
 'A second bus runs 15:15 round Běloves and 15:40 to Bražec; 382 serves Běloves and 383 Skalka.',
 sim('MHD Náchod 381', 80, 'Every 80, 1 bus: Pavlišov, točna 12:35, 13:55, 15:15, 16:35, 17:55, 19:15 round the town and back, 62 minutes.', row(PV, PV, '17:55', 37, core_to=NA)))

CUR = '383'
line(CUR, [NA, SK],
 'Town line of Náchod: bus station – sídliště SUN – Skalka once an hour. The real bus runs only until 15:10; 381 goes to Skalka once more (15:40, back 16:02).',
 sim('MHD Náchod 383', 60, 'Every 60, 1 bus: Náchod, bus station :50 to Skalka, 8 minutes; Skalka :00 back, 10 minutes.', row(NA, SK, '12:50', 19), row(SK, NA, '15:00', 26), window=['12:00', '15:30']))

c['lines'] = LINES
c['unmodelled'] = {
 '378': 'Broumov – Otovice – Nowa Ruda (Poland), licence 001378: only on Saturdays and Sundays and in summer.',
 '361 Karlów': 'Police – Machov – Karlów (Poland), licence 001361: only on Saturdays and Sundays from April to September and in the summer holidays.',
 '000219': 'Coach Charkov – Praha by Náchod, Jaroměř and Hradec Králové: in the timetable every day, but no bus has been recorded on it since August 2021. It seems not to run.',
 '000303': 'Coach Kolomyja – Plzeň by Hradec Králové: in the timetable every day, but no bus was ever recorded on it. It seems not to run.',
 '000457': 'Coach Český Krumlov – Stebnyk by Hradec Králové: in the timetable every day, but no bus was ever recorded on it. It seems not to run.'}
c['coverage_exceptions'] = {
 'Zábrodí, Horní Rybníky, Čertovina': 'A stop on one afternoon trip of 300 (Náchod 13:50, at 14:01) and one in the morning. The other two stops of Horní Rybníky have 301 (Trutnovsko).',
 'Červený Kostelec, pošta': 'A stop between the two stations of Červený Kostelec, on three trips of 340 and one of 301 (7:32, 7:49, 13:01). Both stations have 340 every 30 minutes.',
 'Martínkovice, Chmelnice': 'A stop of Martínkovice on five trips of 372 a day, three of them in the afternoon (13:47, 15:30, 18:38). The other stops of Martínkovice have 372 every hour.',
 'Velichovky, Hustířany, točna': 'On one afternoon trip of 312 (13:52), which runs on from there as 315 to Hořiněves (Hradecko · Jičínsko). Hustířany, autoservis next to it is on 312.',
 'Jetřichov, horní': 'On three trips of 371 early and late (7:23, 21:15, 22:30). Two other stops in Jetřichov have 371, 305 and 375 all day.',
 'Jetřichov, u staré hasičárny': 'As Jetřichov, horní, on the same three trips.',
 'Jaroměř, hřbitov': 'On one morning trip of 306 (7:30). Jakubské předměstí and Zátiší on both sides of it have 306 every hour.',
 'Smiřice, Trotina': 'On two morning trips of 306 to Hradec Králové (6:08 and 7:14). On 410 towards Hradec Králové (Trutnovsko).',
 'Police nad Metují, nákupní centrum': 'A shopping stop on two morning trips of 363 (9:12, 10:45), two minutes from the bus station.',
 'Meziměstí, Starostín, celnice': 'The old customs point, on one trip of 366 at 7:12. Starostín itself is on 364 + 366.'}
c['owner_checks'] = [
 ['Nové Město, Náchodská and Slza', 'Two school stops with 14 and 10 real buses between 13:30 and 14:37; here four (13:52, 14:05, 14:11, 14:26). No bus stops there for Dobruška (14:02, 14:20), Dobřany (14:28), Deštné (14:33), Nový Hrádek (14:35) or Přibyslav (13:49): '
  'those lines start at the railway station.', '332, 336, 337 and 308 from Náchodská instead of the railway station, 3 to 8 minutes longer; 332 then needs 1 bus more.'],
 ['300', 'Typed every 60. The 14:15 from Náchod to Rtyně has no slot of its own, and the 19:55 to Rtyně leaves at 19:35. The stop Čertovina, on the 13:50 only, has no bus here. The 17:05 from Trutnov and the 17:35 and 14:15 from Náchod really go by Horní Kostelec; here 301 (Trutnovsko) runs from there to Náchod and back every two hours; only from Horní Radechová one changes at Červený Kostelec.', 'a line of its own for the 13:50 by Čertovina, every 480, 1 bus more.'],
 ['302', 'Typed every 80. Nine of the 13 real trips are 20 to 35 minutes from a slot, the furthest Náchod 12:45.', 'every 60 at Náchod :20, 2 buses instead of 1.'],
 ['303', 'Typed every 80. Seven of the 11 real trips are 20 to 40 minutes from a slot, the furthest Červený Kostelec 14:10 and Náchod 14:45.', 'the real minutes, every 480 with five times each way, 2 buses instead of 1.'],
 ['305', 'Six buses going home have no slot of their own: Hradec Králové 13:10, 14:10, 15:10, 16:10, 17:10 and 18:10. From 12:00 to 20:00 14 leave and 7 come back; typed are eight each way. The real buses by České Meziříčí are the 14:10, 15:10 and 16:10; here that road has the 12:40, 14:40, 16:40 and 18:40. '
  'From Praha six real buses leave (13:10, 14:10, 15:15, 16:15, 17:15, 19:45) and four are typed (12:15, 14:15, 16:15, 18:15). '
  'Only one real bus leaves Broumov for Praha in these hours (14:05); the slots are four.', 'České Meziříčí at :10 in even hours, the same 3 buses: the real minutes, but then gaps of 30 and 90 minutes from Hradec Králové.'],
 ['375', 'Buses going home have no slot of their own: Náchod 13:35 to Hronov, 13:45 and 14:10 to Broumov. From 12:00 to 20:00 22 buses leave Náchod for Hronov and 16 come back; typed are 17 each way (375, 305 and one 351).', 'the real minutes for these three, 2 buses more.'],
 ['306', 'The 13:53 from Náchod has no slot of its own (the next bus leaves at 14:10).', 'without 306 peak, 1 bus fewer; the 14:45 and the 17:35 then have no slot.'],
 ['308', 'Two buses that really end on the way have no slot of their own: Náchod 14:05 to Česká Čermná and 14:50 to Nový Hrádek.', 'nothing cheaper: every 60 is the real timetable, 3 buses.'],
 ['312', 'Typed every hour on two lines. The 15:43 from Jaroměř past the schools leaves at 16:27 here (and at 12:27), and the 16:30 by the straight road at 17:30; the short trips back from Velichovky at 15:55 and 18:00 are about 30 minutes from a slot.', 'without the line on the straight road, 1 bus fewer; Velichovky and Dubenec then have half of their buses.'],
 ['314', 'Two buses leave Hořičky at 13:00: the round to the factory, which is the real one, and the 314 to Jaroměř, which has no real bus then.', 'without 314 HARTMANN, 1 bus fewer; the factory then has no bus in the afternoon and Hořičky none at 14:00.'],
 ['316', 'Typed every 120 the whole way. The 12:00 from Jaroměř leaves at 12:15, and the 15:42 from Josefov runs from Jaroměř at 16:15 and passes Josefov, letiště at 16:27.', 'the real minutes, every 480 with four times each way, 2 buses instead of 1.'],
 ['320', 'The 17:35 to Červený Kostelec leaves Česká Skalice 2 minutes before a round (17:37), which has no real bus.', 'without 320 Červený Kostelec, 1 bus fewer; no bus then runs from Žernov to Červený Kostelec.'],
 ['330', 'The midday pair needs 2 buses, because the two real buses pass each other on the way.', 'back from Nové Město at 14:38 instead of 14:02, 1 bus instead of 2.'],
 ['332', 'Typed every 90, every bus to Dobřany. Six of the nine real trips are 27 to 43 minutes from a slot, the furthest the 18:45 from Nové Město to Slavoňov (18:02 here); also Nové Město 14:32 and 15:32 and Dobřany 15:19.', 'every 60 at Nové Město :32, 2 buses instead of 1.'],
 ['333', 'The 14:12 of 307 from Nové Město leaves at 14:25 here, when the bus is back from Česká Skalice.', '307 and 333 on lines of their own, 3 buses instead of 2.'],
 ['334', 'Typed every 120. The 13:00 from Nové Město, which starts at Krčín (12:55), leaves náměstí Republiky at 13:15; Náchod 12:12 and 16:12 and Nové Město 15:15 and 17:15 have no real bus.', 'the real minutes, every 480 with two times each way, 2 buses instead of 1.'],
 ['337', 'Typed every 90. Seven of the 10 real trips are 11 to 32 minutes from a slot, the furthest Nové Město 14:11 and 16:08.', 'every 60 at Nové Město :10 and Dobruška :43, the same 1 bus: 14:11, 15:10 and 16:08 then leave within 2 minutes of the real ones, with three more slots each way than real buses.'],
 ['340', 'Typed every 30. The 14:10 from Luko by Stolín starts at the railway station here (14:15); no bus runs from Stolín to Horní Kostelec and Hronov without a change. After 16:15 the slots at :45 from Červený Kostelec and :47 from Hronov have no real bus all the way.', 'every 60 at :15 and :17, the same 2 buses; the real :45 and :50 from 13:45 to 15:50 then have no slot.'],
 ['351', 'No real bus runs at Hronov 16:29 and Stárkov 18:37 (351 Horní Dřevíč), nor at Hronov 13:08 (351 Jívka, really at 5:08). The 12:20 from Stárkov leaves at 12:37.', 'without 351 Jívka, 1 bus fewer; Jívka II then has no bus and the factory none to Hronov.'],
 ['352', 'The 12:42 from Hronov leaves at 12:17. The 12:11 from Malá Čermná by Vysoká Srbská (the bus from Poland) has no slot: from Malá Čermná the buses go back the short way. The 14:07 from ATAS really goes on to Žďárky (14:33); here one changes at Hronov.', 'without 352 ATAS, 1 bus fewer; no bus then runs from Vysoká Srbská and Žďárky to the factory.'],
 ['360', 'The real 19:42 from Police leaves at 19:20 and the 19:03 from Teplice at 19:18.', 'without 360 Vlásenka, 1 bus fewer; Vlásenka then has no bus.'],
 ['361', 'The real 12:19 from Machovská Lhota has no slot of its own. The 16:04 from Police runs the round the other way, by Bělý first; here only its way back from Machovská Lhota (16:19) is typed. The 18:16 from Bělý leaves at 18:52. The 12:20 from Police has no real bus (that is the 12:15).', 'without 361 Velké Petrovice, 1 bus fewer; the stops obecní úřad and most then have no bus.'],
 ['364', 'Typed every 90 to each village. The 15:00 to Vižňov and back at 15:10 are 40 minutes from a slot, the 16:55 from Vižňov 35 and the 13:30 to Ruprechtice 25. On 364 Broumov the way back leaves Ruprechtice at 14:20, 20 minutes after the real bus.', '364 Broumov on its real minutes, 2 buses instead of 1.'],
 ['371', 'The 14:40 from Broumov to Meziměstí and the 15:00 back have no slot of their own. No real bus runs at Broumov 17:30 and 19:30 to Adršpach, Adršpach 18:34 to Trutnov, Adršpach 19:29 to Broumov and Teplice 19:03; the 18:35 from Trutnov really ends at Jívka.', '371 and 408 on lines of their own, 1 bus more.'],
 ['372', 'Typed every 60 to Božanov and every 90 to Otovice. Thirteen of the 24 real trips are 11 to 27 minutes from a slot, the furthest Broumov 14:35 and Božanov, obecní úřad 14:17. Three real trips go by Martínkovice, Chmelnice: the 13:30 to Otovice, and the 15:19 from Božanov and the 18:25 from Broumov, '
  'which join Otovice and Božanov; here no bus runs between the two.', 'the real minutes, every 480 with eight times each way to Božanov and five to Otovice, 5 buses instead of 2.'],
 ['374', 'Typed every 80. Three of the 12 real trips are about 20 minutes from a slot: Broumov 17:10 and 19:08 and Šonov 17:33.', 'the real minutes, every 480 with six times each way, the same 1 bus.'],
 ['376', 'Typed every 60 with one bus. Seven of the 26 real trips are 12 to 25 minutes from a slot, all before 15:00 or after 17:00.', 'the real minutes, every 480 with seven times each way, 3 buses instead of 1.'],
 ['381', 'Typed every 80, always the same round. Eight of the 12 real trips are 12 to 35 minutes from a slot. The trips to Skalka are on 383.', 'every 60, 2 buses instead of 1.'],
 ['382', 'The real 19:30 from Náchod leaves at 18:30.', 'nothing cheaper: one bus.'],
 ['383', 'Typed every 60 all day. The 14:35 from Náchod leaves at 14:50; after 15:10 no real bus of 383 runs, only one of 381 (15:40, back 16:02).', 'every 90, the same 1 bus, with fewer slots in the evening; the real 13:00 and 13:50 are then 30 minutes from a slot.'],
 ['411', 'Typed every 80. Four of the 11 real trips are 28 to 38 minutes from a slot: Náchod 14:30 and 15:45, Dvůr Králové 14:26 and the 13:11 from the ZOO.', 'the real minutes, every 480 with five times each way, 3 buses instead of 2.'],
 ['Road works', '411 is typed while the Dvůr Králové bus station is being rebuilt (until about summer or autumn 2027); see Trutnovsko.', 'nothing to choose: check 411 again when the station opens.'],
 ['421', 'Hourly as in reality, but the 14:35 and the 18:37 from Úpice and the 14:37 and the 18:39 from Česká Skalice take the other of the two roads here, and the 12:35 from Úpice does not go by Mezilečí. No real bus goes by Maršov u Úpice at 14:35; it is 7 minutes later at Hořičky for that.', 'nothing cheaper: 2 buses, as in reality. Without Maršov the 14:35 and the 18:35 are 7 minutes quicker.']]
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable, except the one below.'],
 ['in', '411 Dvůr Králové nad Labem – Náchod', 'The timetable for the rebuilding of the Dvůr Králové bus station is modelled, until about summer or autumn 2027.'],
 ['out', 'Lines of other pages in these towns', '107 + 315, 112 and 311 are on Hradecko · Jičínsko, 262, 263, 267, 309, 313 + 330 and 331 on Rychnovsko, 301, 407 + 451, 408, 410, 417, 422, 423 and 424 on Trutnovsko.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(y['legs']) for x in LINES.values() for y in x['sim']))

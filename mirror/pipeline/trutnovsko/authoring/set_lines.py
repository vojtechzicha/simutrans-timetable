"""The line designs of the Trutnovsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Redone by hand on 22 Dec 2026 for the timetable of Tue 12 Jan 2027 with the simplified-cards rules (kb/rules/bus-sheets.md): one line = one pair of ends = two
rows, an interval where 4 or more trips run each way, the real minutes every 480 otherwise, run-ons marked "přímý vůz" joined where they repeat. The reasoning is in
method-check-2026-12-22.md, the run-ons in through-links.tsv. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
Trips are named by number, or licence/number where a line number has several licences. Edit and rerun scripts/run.py."""
import json, os, re, sys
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
    """one real trip: 25, or '692407/25' where the line number has several licences"""
    L = L or CUR; lic, _, n = str(sp).rpartition('/')
    hit = [t for t in T[L] if t['sp'] == int(n) and (not lic or t['lic'] == lic)]
    assert len(hit) == 1, f'{L} trip {sp}: {[(t["lic"], t["sp"]) for t in hit]}'
    return hit[0]
def piece(sp, fr, to, L=None):
    """the stops of one real trip from fr to to (the last call there) and its running time"""
    t = trip(sp, L); f, o = S(fr, L), S(to, L); i = t['S'].index(f); j = len(t['S']) - 1 - t['S'][::-1].index(o)
    assert j > i, f'{L or CUR} trip {sp}: {f} is not before {o}'
    return t['S'][i:j + 1], t['times'][j] - t['times'][i]
def row(fr, to, at, path, L=None, knot=None, core_to=None, lay=2, then=None, **k):
    """one timed row: leaves fr at the clock time(s) at, on the road and with the running time of the real trip path. knot: the stop where the real trips are read
    (some of them start on the way); then = (stops, minutes): more road after the path's last stop. lay: the shortest turn before it (2 min; 1 where the real bus does it)."""
    st, rt = piece(path, fr, to if not then else trip(path, L)['S'][-1], L); f, o = st[0], S(to, L)
    if then: st, rt = st + then[0], rt + then[1]
    d = dict(fr=f, to=o, stops=k.pop('stops', st), rt=k.pop('rt', rt), lay=lay); at = [at] if isinstance(at, str) else at
    assert d['stops'][-1] == o, (CUR, fr, to, d['stops'][-1])
    if knot:
        kn = S(knot, L); t = trip(path, L); kr = t['times'][t['S'].index(kn)] - t['times'][t['S'].index(f)]
        d.update(knot=kn, knot_rt=kr, knot_at=[hm(lib.tmin(x) + kr) for x in at])
    else: d['at'] = list(at)
    if core_to: d['core_to'] = S(core_to, L)
    if L: d['lines'] = [L]
    for x in ('via', 'notvia'):
        if x in k: k[x] = [S(v, L) for v in k[x]]
    d.update(k); return d
def on(L, fr, to, path):
    """the bus runs straight on as line L with its passengers (marked "přímý vůz" in the timetable): the stop where the number changes gets no time"""
    st, rt = piece(path, fr, to, L)
    return dict(fr=st[0], to=st[-1], stops=st, rt=rt, lines=[L], untimed=True, board=True, note=f'numbered {L} from here, the passengers stay on')
def empty(a, b, rt): return dict(fr=a, to=b, stops=[a, b], rt=rt, note='empty, no stops on the way', untimed=True, empty=True)
def sim(name, every, why, *legs, window=None):
    last = [CUR]
    for g in legs:
        if g.get('empty') and 'lines' not in g: g['lines'] = list(last)
        last = g.get('lines', [CUR])
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def line(L, core, note, *sims, anchor=None):
    assert L not in LINES, L
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

TA, VR, DK = 'Trutnov, autobusová stanice', 'Vrchlabí, autobusová stanice', 'Dvůr Králové nad Labem, autobusová stanice'
DKZ, HO, UP = 'Dvůr Králové nad Labem, železniční stanice', 'Hostinné, autobusová stanice', 'Úpice, most F. L. Riegra'
PEC, SV, JL, MU = 'Pec pod Sněžkou, autobusová stanice', 'Svoboda nad Úpou, autobusová stanice', 'Janské Lázně, kolonáda', 'Malá Úpa, Pomezní Boudy'
SM, HK, PR = 'Špindlerův Mlýn, autobusová stanice', 'Hradec Králové, Terminál HD', 'Praha, Černý Most'

# ------------------------------------------------------------------------------------------------ Vrchlabí
CUR = '400'
line(CUR, [TA, 'Mladé Buky, Hertvíkovice, horní zastávka', 'Rudník, pošta', VR],
 'Hourly Trutnov – Mladé Buky – Rudník – Vrchlabí. Two roads through Mladé Buky: past the Kalná Voda railway station and Mladé Buky, střed, or through the town (škola, Faltisova). Each of the two Simutrans lines goes out by one road and back by the other, '
 'every two hours. Simplified: the real 16:30 and 18:30 from Trutnov and the 12:37 and 18:37 from Vrchlabí go through the town; the real buses have gaps at 17:30 from Trutnov and after 18:37 from Vrchlabí, and the 17:37 from Vrchlabí ends at Rudník.',
 sim('400', 120, 'Trutnov :30 in even hours past the Kalná Voda railway station (50 minutes), Vrchlabí :35 in odd hours through Mladé Buky town (49 minutes). 1 bus.',
     row(TA, VR, '14:30', 20), row(VR, TA, '15:35', 37)),
 sim('400 Mladé Buky', 120, 'Trutnov :30 in odd hours through Mladé Buky town (50 minutes), Vrchlabí :37 in even hours past the Kalná Voda railway station (49 minutes). 1 bus.',
     row(TA, VR, '15:30', 22), row(VR, TA, '14:37', 23)))

CUR = '413'
line(CUR, [VR, HO, 'Mostek, Debrné, most', DKZ],
 'Vrchlabí – Lánov – Hostinné hourly, every second bus on to Mostek and Dvůr Králové; two buses run both parts in turn. The 18:35 from Vrchlabí really goes through Dolní Dvůr. Simplified: the short bus leaves Hostinné at :15 in even hours; its real trip back is the 15:45.',
 sim('413', 120, 'Vrchlabí :45 in even hours to the Dvůr Králové railway station (64 minutes), back :03 in even hours (69 minutes); then Vrchlabí :45 in odd hours to Hostinné (25 minutes), back :15 in even hours (27 minutes). 2 buses.',
     row(VR, DKZ, '14:45', 17), row(DKZ, VR, '14:03', 14), row(VR, HO, '15:45', 33, notvia=[DKZ]), row(HO, VR, '16:15', 20, notvia=[DKZ])))

CUR = '452'; BU = 'Vrchlabí, Bucharova'
line(CUR, [HO, 'Kunčice nad Labem, pošta', VR],
 'Hostinné – Klášterská Lhota – Kunčice – Vrchlabí: Hostinné 13:00 and 15:20, back 14:05 from Vrchlabí, Bucharova. The real bus goes back the second time as 413 (Vrchlabí 15:50); here it goes back as 452 at 16:05.',
 sim('452', 480, 'Hostinné 13:00 and 15:20 to the Vrchlabí bus station (27 minutes), empty to Bucharova, back to Hostinné at 14:05 and 16:05 (37 minutes). 1 bus.',
     row(HO, VR, ['13:00', '15:20'], 9), empty(VR, BU, 8), row(BU, HO, ['14:05', '16:05'], 6)))

CUR = '453'; CD = 'Černý Důl, náměstí'
line(CUR, [VR, CD, 'Svoboda nad Úpou, autobusová stanice', PEC, MU],
 'Every two hours Vrchlabí – Černý Důl – Janské Lázně, Lesní dům – Svoboda – Pec pod Sněžkou – Malá Úpa, and the short trips Vrchlabí – Svoboda. Simplified: here every bus runs on from Pec to Malá Úpa; really the 16:10 from Vrchlabí does and the 16:21 and 18:21 '
 'back start there, and the other buses turn at Pec. The real 14:10 from Vrchlabí comes from Špindlerův Mlýn (13:40); that road has 405 (Mladoboleslavsko) and 530 (Hradecko · Jičínsko).',
 sim('453', 120, 'Vrchlabí :10 in even hours, at Pec 13:11, 15:11 …, Malá Úpa :21 in even hours, at Pec 12:51, 14:51 …; 86 and 88 minutes. 2 buses, as many as with the turn at Pec.',
     row(VR, MU, '16:10', 25, core_to=PEC), row(MU, VR, '16:21', 14, knot=PEC, core_to=CD)),
 sim('453 Svoboda', 480, 'Vrchlabí 14:42 and 19:23 to Svoboda through Rudník, Bolkov (33 minutes), back 14:01 and 16:15 (34 minutes). 1 bus.',
     row(VR, SV, ['14:42', '19:23'], 47, notvia=[PEC]), row(SV, VR, ['14:01', '16:15'], 6, notvia=[PEC])))

CUR = '454'; DDM, DDN = 'Dolní Dvůr, hotel Morava', 'Dolní Dvůr, náměstí'
line(CUR, [VR, 'Lánov, Horní Lánov, most', DDN, DDM],
 'Hourly by one bus. Some real buses turn at Dolní Dvůr, náměstí, one minute short of hotel Morava. Simplified: the real buses leave Vrchlabí 12:35, 13:35, 14:35, 15:40 and 17:00, and 413 passes at 18:35.',
 sim('454', 60, 'Vrchlabí :35, hotel Morava :56, 15 and 16 minutes. 1 bus.', row(VR, DDM, '14:35', 17, core_to=DDN), row(DDM, VR, '14:56', 18, knot=DDN)))

CUR = '455'; ZZ, DKA = 'Horní Olešnice, Zadní Ždírnice', 'Dolní Kalná, autobusová stanice'
line(CUR, [VR, 'Dolní Branná, mostek', DKA, ZZ],
 'Every two hours Vrchlabí – Dolní Branná – Dolní Kalná – Zadní Ždírnice by one bus. Simplified: the real 16:00 and 17:35 from Vrchlabí and the 16:30 back run only as far as Dolní Kalná.',
 sim('455', 120, 'Vrchlabí :30 in even hours, Zadní Ždírnice :37 in odd hours, 50 and 41 minutes. 1 bus.', row(VR, ZZ, '14:30', 11, core_to=DKA), row(ZZ, VR, '13:37', 8, knot=DKA)))

CUR = '456'; ST = 'Strážné, náměstí'
line(CUR, [VR, ST], 'Three afternoon round trips by one bus, on the real minutes.',
 sim('456', 480, 'Vrchlabí 12:40, 14:45 and 16:35, Strážné 13:02, 15:07 and 16:57, 19 minutes. 1 bus.', row(VR, ST, ['12:40', '14:45', '16:35'], 7), row(ST, VR, ['13:02', '15:07', '16:57'], 8)))

CUR = '460'; RP, CO, CK, AK, LF = 'Rudník, pošta', 'Čermná, obecní úřad', 'Čermná, konečná', 'Rudník, AKWEL', 'Rudník, Lázně Fořt'; HZ = 'Hostinné, železniční stanice'
a_, m_ = piece(50, HO, LF); b_, n_ = piece(25, LF, VR)
line(CUR, [HO, 'Rudník, Arnultovice, kulturní dům', RP, 'Chotěvice, kostel', CO],
 'From Hostinné to Rudník hourly, to Čermná every 90 minutes, to the AKWEL works at the shift change, and once a day by Lázně Fořt to Vrchlabí. At Rudník the bus goes back as 460 in a few minutes. The real 13:01 from Rudník runs on to Čermná; here everyone changes at Hostinné. Simplified: every bus back from Rudník goes round by the AKWEL works '
 '(really every second one), and every Čermná bus goes to konečná (really the 14:45).',
 sim('460', 60, 'Hostinné railway station :43, bus station :45, to Rudník, pošta (13 minutes), back :02 round by AKWEL to the railway station (18 minutes). 1 bus.', row(HZ, RP, '16:43', '691460/34', knot=HO), row(RP, HZ, '16:02', '691460/27', core_to=HO)),
 sim('460 Čermná', 90, 'Hostinné 13:16, 14:46, 16:16 … through Chotěvice to Čermná, konečná (20 minutes), back 13:38, 15:08, 16:38 … through Podhájí (12 minutes). 1 bus.',
     row(HO, CK, '14:46', '691460/41', core_to=CO), row(CK, HO, '15:08', '691460/30', knot=CO)),
 sim('460 AKWEL', 480, 'Shift change: Hostinné 13:33 and 14:17 to the AKWEL works, back 13:46 and 14:30, 11 minutes. 1 bus.', row(HO, AK, ['13:33', '14:17'], '691460/26'), row(AK, HO, ['13:46', '14:30'], '691460/21')),
 sim('460 Lázně Fořt', 480, 'Hostinné 15:23 by Rudník, Černý Důl, Fořt and Lázně Fořt to Vrchlabí (41 minutes); back Vrchlabí 20:40 by Rudník (23 minutes; it repeats at 12:40). The only bus of Fořt and Lázně Fořt. 1 bus.',
     row(HO, VR, '15:23', '691460/50', stops=a_ + b_[1:], rt=41, then=([VR], 0), core_to=LF), row(VR, HO, '20:40', '691460/45')), anchor='15:00')

CUR = '696480'; HA, OS, STR, HE = 'Vrchlabí, Harta', 'Vrchlabí, odbočka Strážné', 'Vrchlabí, Střelnice', 'Vrchlabí, Herlíkovice'
a1, m1 = piece(20, HA, VR); a2, m2 = piece(12, VR, HE)
line(CUR, [HA, VR, 'Vrchlabí, náměstí T. G. Masaryka', OS],
 'The town line Harta – railway station – bus station – Liščí kopec – hospital – náměstí – odbočka Strážné, with two trips to Herlíkovice and one to Střelnice. Simplified: the real buses have no repeating minute; the typed ones leave Harta 13:30, 14:40, 15:00, 15:23, 16:30 and 18:00.',
 sim('MHD Vrchlabí', 90, 'Harta 13:30, 15:00, 16:30, 18:00, odbočka Strážné 14:00, 15:30, 17:00, 18:30, 27 and 32 minutes. 1 bus.', row(HA, OS, '13:30', 14), row(OS, HA, '14:00', 21)),
 sim('MHD Vrchlabí Herlíkovice', 480, 'Harta 12:21 and 15:23 by Berlín to Herlíkovice (36 minutes), back 13:00 and 16:00 by Valteřická and Berlín (39 minutes). The first trip really starts at the bus station (12:30). 1 bus.',
     row(HA, HE, ['12:21', '15:23'], 20, stops=a1 + a2[1:], rt=m1 + m2, core_to=HE, knot=VR), row(HE, HA, ['13:00', '16:00'], 27, lay=1)),
 sim('MHD Vrchlabí Střelnice', 480, 'Harta 14:40 to Střelnice, back 15:20, 26 minutes; the only bus of Střelnice in the afternoon. 1 bus.', row(HA, STR, '14:40', 18), row(STR, HA, '15:20', 25)))

# ------------------------------------------------------------------------------------------------ Trutnov regional
CUR = '401'; ZN, KR, BN, KOL = 'Žacléř, náměstí', 'Bernartice, Křenov', 'Bernartice, náměstí', 'Trutnov, Horní Staré Město, Kolonky'   # Kolonky: only on the way round through Babí first
line(CUR, [TA, 'Trutnov, Poříčí, náměstí', BN, ZN, 'Trutnov, Babí, střed'],
 'A ring Trutnov – Bernartice – Žacléř – Babí – Trutnov, hourly each way round. Each bus runs it through Poříčí first and then, a few minutes later, through Babí first; that way round goes by Královec in odd hours and by Lampertice in even hours. The real 17:13 through Poříčí ends at Žacléř. '
 'The 15:07 from Žacléř by Královec to Trutnov is left out.',
 sim('401', 120, 'Four times round, all from the Trutnov bus station: :13 in even hours through Poříčí, :33 in odd hours through Babí and Královec, :13 in odd hours through Poříčí, :33 in even hours through Babí and Lampertice; 74, 75, 74 and 75 minutes. 3 buses.',
     row(TA, TA, '14:13', 56, core_to=ZN, notvia=[KOL]), row(TA, TA, '15:33', 57, core_to=ZN, via=['Královec, obecní úřad', KOL]),
     row(TA, TA, '15:13', 56, core_to=ZN, notvia=[KOL]), row(TA, TA, '14:33', 3, core_to=ZN, via=['Lampertice, dolní', KOL])),
 sim('401 Křenov', 480, 'Žacléř 13:02 by Královec to Bernartice, Křenov (25 minutes), back 13:33 (24 minutes); Žacléř 14:12 by Lampertice to Bernartice, náměstí (16 minutes), back 14:40 by Královec (17 minutes). 1 bus.',
     row(ZN, KR, '13:02', 47), row(KR, ZN, '13:33', 46), row(ZN, BN, '14:12', 49, notvia=[TA, KR]), row(BN, ZN, '14:40', 52, notvia=[TA, KR])))

CUR = '402'; HSB, PI = 'Staré Buky, Horní Staré Buky, točna', 'Pilníkov, náměstí'
line(CUR, [TA, 'Vlčice, hostinec', HSB, PI],
 'Trutnov – Volanov – Vlčice – Staré Buky – Pilníkov every 90 minutes; at Pilníkov the bus goes back as 402 in a minute or two and the passengers can stay on. Simplified: the real 16:05 and 17:35 from Trutnov turn at Horní Staré Buky.',
 sim('402', 90, 'Trutnov 13:05, 14:35, 16:05, 17:35, Pilníkov 13:48, 15:18, 16:48, 18:18, 41 and 43 minutes. 1 bus.', row(TA, PI, '14:35', 11, core_to=HSB), row(PI, TA, '15:18', 10, knot=HSB)))

CUR = '403'
line(CUR, [TA, 'Mladé Buky, škola', SV, JL, MU],
 'Trutnov – Mladé Buky – Svoboda – Janské Lázně, kolonáda – Horní Maršov – Malá Úpa on the real minutes. The real 12:50 from Trutnov does not go by Janské Lázně. At Malá Úpa the real 14:55 and 17:15 go on to Vrchlabí as 453 (everyone changes); the 15:20 back has no real bus.',
 sim('403', 480, 'Trutnov 12:50, 14:55 and 17:15, Malá Úpa 13:45, 15:20 and 17:55, 66 minutes. 2 buses.', row(TA, MU, ['12:50', '14:55', '17:15'], 13), row(MU, TA, ['13:45', '15:20', '17:55'], 8)))

CUR = '404'
line(CUR, [TA, 'Mladé Buky, škola', SV, JL],
 'Trutnov – Mladé Buky – Svoboda – Janské Lázně, kolonáda, three buses in the afternoon by one bus. The real 12:48 and 16:48 are short trips from Svoboda and the 13:05 back ends there; here they run from and to Trutnov. The real 20:15 back leaves at 19:50. '
 'The real 13:50 from Trutnov to Pec is a slot of 410, which does not stop at Dolní Staré Město and Kalná Voda.',
 sim('404', 480, 'Trutnov 12:24, 16:24 and 19:15 (at Svoboda 12:48, 16:48 and 19:39), Janské Lázně 13:05, 16:55 and 19:50, 30 minutes. 1 bus.', row(TA, JL, ['12:24', '16:24', '19:15'], 47, knot=SV), row(JL, TA, ['13:05', '16:55', '19:50'], 24, lay=1, core_to=SV)))

CUR = '410'
b24_ = piece('691410/24', PEC, HK)[0]; assert b24_[-2:] == ['Holohlavy', HK]; b24_ = b24_[:-1] + ['Smiřice, Trotina', HK]   # between them as on 642306/33 and /43 (2 minutes after Holohlavy), its only two buses; 1 minute more
line(CUR, [HK, 'Jaroměř, Terminál HD', DK, TA, SV, JL, PEC],
 'Hradec Králové – Jaroměř – Dvůr Králové – Trutnov – Svoboda – Janské Lázně – Pec pod Sněžkou every two hours, and in the other hours Trutnov – Dvůr Králové. Together with 407 about every half hour Trutnov – Dvůr Králové. Simplified: here every long bus runs all the way; really the 12:26 and 18:33 from Hradec Králové '
 'and the 17:32 from Pec end at Trutnov (404 goes on to Pec at 13:50), and the 18:03 from Dvůr Králové goes on to Svoboda; the 18:33 also stops at Trutnov, Nový Rokytník, which has 407 and the short 410. The 13:40 and 16:55 from Hradec Králové to Dvůr Králové are buses going home: seven leave Hradec Králové for Dvůr Králové from 12:00 to 20:00 (with the 12:50 of 451), three come back. Left out as single fast buses: the 6:20 from Trutnov to Hradec Králové (67 minutes, 5 stops) and that 16:55 back to Dvůr Králové (38 minutes, 4 stops). Smiřice, Trotina, on the way to Hradec Králové only, really has just two morning buses of 306 (6:08 and 7:14).',
 sim('410', 120, 'Hradec Králové :26 in even hours (132 minutes), Pec :18 in odd hours by the Trutnov průmyslová zóna and Smiřice, Trotina (150 minutes). 3 buses.', row(HK, PEC, '16:26', '691410/31', core_to=TA), row(PEC, HK, '13:18', '691410/24', core_to=TA, stops=b24_, rt=150)),
 sim('410 Dvůr Králové', 120, 'Trutnov :10 in odd hours to the Dvůr Králové railway station (40 minutes), back :03 in even hours (47 minutes). 1 bus.', row(TA, DKZ, '15:10', '691410/44'), row(DKZ, TA, '14:03', '691410/45')))

CUR = '407'; DKP, JA = 'Dvůr Králové nad Labem, pošta', 'Jaroměř, Terminál HD'
line(CUR, [TA, 'Hajnice, obecní úřad', DKP, DK, JA],
 'Trutnov – Hajnice – Dvůr Králové. Every two hours the bus runs on as 451 to Jaroměř and back; the 15:49 and 17:54 arrivals from Jaroměř really run on to Trutnov as 407 with the passengers on board (also the 20:49). In the other hours 407 runs alone, so it is hourly.',
 sim('407 + 451', 120, 'Trutnov :35 in odd hours to Dvůr Králové as 407 (41 minutes), on to Jaroměř as 451 (28 minutes); Jaroměř :25 in odd hours to Dvůr Králové as 451 (24 minutes), on to Trutnov as 407 (44 minutes). The number changes at the Dvůr Králové bus station. 2 buses.',
     row(TA, DK, '15:35', '692407/20', core_to=DKP), on('451', DK, JA, '692451/59'), row(JA, DK, '15:25', '692451/60', L='451'), on('407', DK, TA, '692407/19')),
 sim('407', 120, 'Trutnov :35 in even hours to Dvůr Králové (41 minutes), back :43 in even hours by the Trutnov průmyslová zóna (47 minutes). 2 buses.', row(TA, DK, '14:35', '692407/18', core_to=DKP), row(DK, TA, '16:43', '692407/21', knot=DKP)))

CUR = '451'
line(CUR, [DK, 'Jaroměř, Husova', JA],
 'Dvůr Králové – Jaroměř, run together with 407 to and from Trutnov: the Simutrans line 407 + 451 is on the card of 407. The 12:50 Hradec Králové – Vrchlabí is a bus going home (it left Vrchlabí at 5:32); its road is on 410 and 413. The school trip Dvůr Králové 13:40 – Kuks, parkoviště is left out.')

CUR = '406'; JI, NP = 'Jičín, autobusová stanice', 'Nová Paka, autobusová stanice'
line(CUR, [TA, 'Pilníkov, náměstí', HO, 'Horka u Staré Paky, autobusová stanice', NP, JI],
 'Trutnov – Pilníkov – Hostinné – Horka – Nová Paka – Jičín every 90 minutes, with short buses Nová Paka – Jičín. Simplified: the real 18:10 from Trutnov ends at Nová Paka and the 14:32 from Jičín at Hostinné; the 14:30 from Nová Paka goes by Lužany (served by 507, Hradecko · Jičínsko).',
 sim('406', 90, 'Trutnov 12:10, 13:40, 15:10, 16:40, 18:10 (103 minutes), Jičín 12:32, 14:02, 15:32, 17:02, 18:32 by Úbislavice, Stav (107 minutes). 3 buses.', row(TA, JI, '13:40', '692406/16', core_to=NP), row(JI, TA, '12:32', '691406/23', core_to=HO)),
 sim('406 Nová Paka', 480, 'Nová Paka 13:00, 14:30 and 17:00 by Úbislavice, Stav to Jičín (27 minutes), back 13:34, 15:04 and 17:32 the same way (26 minutes). 1 bus.',
     row(NP, JI, ['13:00', '14:30', '17:00'], '631406/58', notvia=[TA]), row(JI, NP, ['13:34', '15:04', '17:32'], '631406/69')))

CUR = '408'; JS = 'Jívka, SKJ'
line(CUR, [TA, 'Radvanice, autobusová stanice', 'Jívka, Horní Vernéřovice, autobusová stanice'],
 'Trutnov – Chvaleč – Radvanice – Jívka – Adršpach runs on as 371 to Broumov with the passengers on board; that line is 371 + 408 on Náchodsko. Here is the trip to the Jívka factory.',
 sim('408 Jívka', 480, 'Trutnov 13:35 to Jívka, SKJ, back 14:12, 35 minutes. 1 bus.', row(TA, JS, '13:35', '691408/23'), row(JS, TA, '14:12', '691408/20')))

CUR = '414'; KA, DN, SD = 'Vítězná, Kocléřov, kašna', 'Nemojov, Dolní Nemojov', 'Nemojov, Starobucké Debrné'
back_ = [hm(t['dep']) for t in T[CUR] if t['S'][0] == DK and SD in t['S'] and KA in t['S'][t['S'].index(SD):]]      # the rounds that run by Verdek first
line(CUR, [DK, 'Kocbeře, odbočka Vítězná', KA, SD, DN],
 'One bus on its real round of the afternoon: the ring Verdek – Nemojov – Vítězná – Kocbeře at 12:35, the same ring the other way round at 13:38 and 15:38, and in between Kocbeře – Vítězná – Starobucké Debrné and back. Every four hours again: 16:35 stands for the real 16:38 to Kocléřov, 18:39 for the 18:38, which turns at Kocléřov.',
 sim('414', 240, 'Dvůr Králové 12:35 round by Verdek first (47 minutes); 13:38 round by Kocbeře first (47 minutes); 14:39 to Starobucké Debrné (27 minutes), back 15:07 (26 minutes); 15:38 round by Kocbeře first (47 minutes). 1 bus.',
     row(DK, DK, '12:35', 12, core_to=KA, only=back_), row(DK, DK, '13:38', 11, core_to=DN, skip=back_), row(DK, SD, '14:39', 9, core_to=KA, notvia=[DN]), row(SD, DK, '15:07', 14, lay=1, knot=KA, notvia=[DN]), row(DK, DK, '15:38', 11, core_to=DN, skip=back_)))

CUR = '415'; BT, TR = 'Bílá Třemešná, u kostela', 'Trotina, obecní úřad'
line(CUR, [DK, BT, 'Třebihošť, točna', 'Doubravice, kaple', DKZ],
 'One bus round Třebihošť, both ways in turn. Simplified: the real 16:50 leaves 30 minutes before its slot, and the 18:05 ends at Třebihošť.',
 sim('415', 180, 'Dvůr Králové 12:20, 15:20 and 18:20 through Bílá Třemešná first (53 minutes); 14:20 and 17:20 through the railway station, Doubravice and Trotina first (48 minutes). 1 bus.',
     row(DK, DK, '15:20', 12, via=[BT], core_to='Třebihošť, točna'), row(DK, DK, '14:20', 5, via=[TR], core_to='Třebihošť, točna')))

CUR = '417'; LI, DS = 'Libotov', 'Dubenec, škola'
a3, m3 = piece(3, DK, DS); a5, m5 = piece(5, DS, LI)
line(CUR, [DK, DKZ, 'Doubravice, kaple', DS, LI],
 'Two rounds by one bus on the real minutes, by Dubenec to Libotov and back; at Libotov it goes back as 417 in a minute, the passengers stay on. The first one goes straight from Dubenec to Libotov and back by Hřibojedy, the second out by Velichovky and Litíč and straight back. '
 'The 16:00 from Dvůr Králové by Libotov to Dubenec is a bus going home and left out.',
 sim('417', 480, 'Dvůr Králové 12:05 (52 minutes, at Dubenec 12:30 to 12:50), Libotov 12:58 (47 minutes); Dvůr Králové 14:20 (54 minutes), Libotov 15:15 (35 minutes). 1 bus.',
     row(DK, LI, '12:05', 3, stops=a3 + a5[1:], rt=trip(5)['arr'] - trip(3)['dep'], then=([LI], 0), core_to=DS), row(LI, DK, '12:58', 8, lay=1), row(DK, LI, '14:20', 7, core_to=DS), row(LI, DK, '15:15', 10, lay=1)))

CUR = '419'; KL, KO = 'Kohoutov, Kladruby', 'Kohoutov, obecní úřad'
line(CUR, [DK, 'Kocbeře, škola', KO, KL],
 'Dvůr Králové – Kocbeře – Kohoutov every 90 minutes by one bus. Simplified: the real 16:05 and 17:35 end at Kohoutov, obecní úřad, two stops before Kladruby.',
 sim('419', 90, 'Dvůr Králové 13:03, 14:33, 16:03, 17:33, Kohoutov, Kladruby 13:26, 14:56, 16:26, 17:56, 21 and 20 minutes. 1 bus.', row(DK, KL, '14:33', '692419/5', core_to=KO, knot='Dvůr Králové nad Labem, 17. listopadu'), row(KL, DK, '14:56', '692419/10', knot=KO)))

CUR = '462'
line(CUR, [HO, 'Mostek, autobusová stanice', BT, DK],
 'Hostinné – Mostek – Bílá Třemešná – Dvůr Králové, one trip each way about the same time, so two buses. The real 16:45 from Hostinné ends at Mostek; here it runs through and goes back at 17:40.',
 sim('462', 480, 'Hostinné 14:45 and 16:45, Dvůr Králové 14:52 and 17:40, 46 and 45 minutes. 2 buses.', row(HO, DK, ['14:45', '16:45'], 3, core_to='Mostek, autobusová stanice'), row(DK, HO, ['14:52', '17:40'], 6)))

CUR = '522'; HR, LZ = 'Hořice, autobusová stanice', 'Lanžov, Lhotka'
line(CUR, [DK, 'Miletín, náměstí', HR],
 'Hourly Dvůr Králové – Miletín – Hořice, :35 from both ends, every second bus round by Lanžov, Lhotka and Miřejov. Each of the two Simutrans lines goes by Lanžov one way and straight the other way. Simplified: really only the 12:30 from Dvůr Králové and the 14:35 from Hořice go by Lanžov. The short trips Hořice – Miletín are slots of the hourly line.',
 sim('522', 120, 'Dvůr Králové :35 in odd hours by the straight road through Bílé Poličany (43 minutes), Hořice :35 in even hours round by Lanžov (51 minutes). 1 bus.', row(DK, HR, '15:35', '692522/18', core_to='Miletín, náměstí'), row(HR, DK, '14:35', '692522/15')),
 sim('522 Lanžov', 120, 'Dvůr Králové :35 in even hours round by Lanžov (48 minutes), Hořice :35 in odd hours by the straight road through Bílé Poličany (45 minutes). 1 bus.', row(DK, HR, '12:35', '692522/12'), row(HR, DK, '15:35', '692522/19')))

CUR = '975'; JIL = 'Jilemnice, autobusové nádraží'; MZ = 'Martinice v Krkonoších, železniční stanice'
b15_ = piece('671975/15', JIL, DK)[0]; k_ = b15_.index('Martinice v Krkonoších, křižovatka') + 1; assert b15_[k_] == 'Martinice v Krkonoších, kulturní dům'; b15_ = b15_[:k_] + [MZ] + b15_[k_:]   # the railway station as on 671975/3 (5:36), 2 minutes more
line(CUR, [DK, 'Mostek, autobusová stanice', 'Horka u Staré Paky, autobusová stanice', 'Studenec, Na špici', JIL],
 'Dvůr Králové – Bílá Třemešná – Mostek – Borovnice – Horka – Studenec – Jilemnice every two hours. Two roads back at Mostek: by Horní Brusnice, or by Souvrať as the real 15:33 from Jilemnice, so there are two Simutrans lines every four hours. The real 13:38 from Jilemnice does not go by Bukovina u Čisté, and only morning buses really call at the Martinice railway station. The last bus, 19:28 from Dvůr Králové, really ends at Mostek.',
 sim('975', 240, 'Dvůr Králové 15:21 and 19:21 (68 minutes), Jilemnice 13:33 and 17:33 by the Martinice railway station, Bukovina u Čisté and Horní Brusnice (78 minutes). 1 bus.', row(DK, JIL, '15:21', '670975/18', core_to='Mostek, autobusová stanice'), row(JIL, DK, '17:33', '671975/15', stops=b15_, rt=78)),
 sim('975 Souvrať', 240, 'Dvůr Králové 13:13 and 17:13 (68 minutes), Jilemnice 15:33 and 19:33 by Souvrať (73 minutes). 1 bus.', row(DK, JIL, '13:13', '670975/14', core_to='Mostek, autobusová stanice'), row(JIL, DK, '15:33', '670975/13')))

CUR = '457'; PK, BV, NPA = 'Pecka, náměstí', 'Borovnička, železniční zastávka', 'Nová Paka, autobusová stanice'
c1, _ = piece(12, NPA, BV); c2, _ = piece(3, BV, PK); d1, _ = piece(14, PK, BV); d2, _ = piece(11, BV, NPA)
line(CUR, [NPA, 'Horka u Staré Paky, autobusová stanice', BV, PK],
 'Nová Paka – Horka – Borovnice – Borovnička and on by Borovnice to Pecka, one round a day by one bus on the real minutes: to Pecka in the morning, back in the afternoon. At Borovnička the bus goes on as 457. It does not run in the summer holidays.',
 sim('457', 480, 'Nová Paka 6:00 to Pecka (40 minutes; it repeats at 14:00), Pecka 15:30 to Nová Paka (45 minutes, at Borovnička 15:47 to 15:55). 1 bus.',
     row(NPA, PK, '6:00', 12, stops=c1 + c2[1:], rt=trip(3)['arr'] - trip(12)['dep'], then=([PK], 0), core_to=BV),
     row(PK, NPA, '15:30', 14, stops=d1 + d2[1:], rt=trip(11)['arr'] - trip(14)['dep'], then=([NPA], 0), core_to=BV)))

# ------------------------------------------------------------------------------------------------ Úpice, CDS Náchod
CUR = '301'; UO, NA, CKO = 'Úpice, most II. odboje', 'Náchod, autobusová stanice', 'Červený Kostelec, autobusová stanice'; MG = 'Maršov u Úpice, garáž'
line(CUR, [TA, 'Trutnov, Poříčí, náměstí', 'Suchovršice, továrna', UP, UO, 'Rtyně v Podkrkonoší, autobusová stanice', CKO, NA],
 'Trutnov – Poříčí – Suchovršice – Úpice hourly; every second bus goes on through Rtyně and Červený Kostelec to Náchod, the other as 421 to Maršov u Úpice. Červený Kostelec – Náchod hourly too: at Náchod the bus from Trutnov first runs a short round to Červený Kostelec. '
 'The real 12:35 and 15:35 from Trutnov run on as 421 to Maršov with the passengers on board, and the 12:31, 13:21 and 16:31 from Maršov run on to Trutnov as 301. Simplified: really one bus each way runs all the way Trutnov – Náchod (14:40 and 15:05), and some buses turn at Úpice, most II. odboje. '
 'The 14:15 from Trutnov runs on as 422 to Hajnice, and the 19:00 from Červený Kostelec to Trutnov comes from Náchod as 300 (Náchodsko); both are left to the hourly buses. 300 (Náchodsko) runs Trutnov – Úpice – Náchod hourly by another road.',
 sim('301', 120, 'Trutnov :40 in even hours to Náchod (78 minutes); Náchod :05 in even hours to Červený Kostelec (20 minutes), back :35 in even hours (20 minutes); Náchod :05 in odd hours to Trutnov (85 minutes). 2 buses.',
     row(TA, NA, '14:40', '642301/27', core_to=UP), row(NA, CKO, '14:05', '642301/68', notvia=[TA]), row(CKO, NA, '16:35', '642301/73', notvia=[TA]), row(NA, TA, '15:05', '642301/36', knot=UP)),
 sim('301 + 421', 120, 'Trutnov :35 in odd hours to Úpice as 301 (26 minutes), on to Maršov u Úpice, garáž as 421 (17 minutes); back :31 in even hours to Úpice as 421 (19 minutes), on to Trutnov as 301 (28 minutes). The number changes at Úpice, most F. L. Riegra. 1 bus.',
     row(TA, UP, '15:35', '642301/31'), on('421', UP, MG, 11), row(MG, UP, '16:31', 16, L='421'), on('301', UP, TA, '642301/38')))

CUR = '421'
line(CUR, [UP, MG], 'Úpice – Hořičky – Česká Skalice is on Náchodsko. The trips Úpice – Maršov u Úpice, garáž run together with 301 to and from Trutnov: the Simutrans line 301 + 421 is on the card of 301.')

CUR = '422'; HJ = 'Hajnice, obecní úřad'
line(CUR, [UP, 'Libňatov, prodejna', 'Maršov u Úpice, dolní', HJ],
 'One bus, two rounds on the real minutes: both out through Maršov, back the first time through Radeč, the second time through Maršov. The real 14:43 comes from Trutnov as 301 (14:15).',
 sim('422', 480, 'Úpice 13:52 (23 minutes), Hajnice 14:17 through Radeč (16 minutes); Úpice 14:43 (24 minutes), Hajnice 15:09 through Maršov (24 minutes). 1 bus.',
     row(UP, HJ, '13:52', 7), row(HJ, UP, '14:17', 8), row(UP, HJ, '14:43', 5), row(HJ, UP, '15:09', 6)))

CUR = '423'; MS, SU, TD = 'Malé Svatoňovice, železniční stanice', 'Suchovršice, hasičská zbrojnice', 'Rtyně v Podkrkonoší, Tmavý Důl'; BH, OD = 'Trutnov, Bohuslavice', 'Malé Svatoňovice, Odolov'
line(CUR, [SU, 'Úpice, Veselka', UP, 'Batňovice, kostel', MS, OD, TD, BH],
 'Suchovršice – Úpice – Malé Svatoňovice hourly, every second bus on to Odolov and Tmavý Důl, and a round from Tmavý Důl every two hours: as 423 to Úpice, as 424 by Bohuslavice and Velké Svatoňovice to Malé Svatoňovice, as 423 back to Tmavý Důl. The bus of the 14:19 from Tmavý Důl really runs that round with the passengers on board. '
 'Simplified: the real buses to and from Tmavý Důl wait about a quarter of an hour at Malé Svatoňovice for the train; here they run straight through.',
 sim('423', 120, 'Malé Svatoňovice :05 in even hours to Suchovršice (16 minutes), back :33 in even hours (17 minutes), at Úpice :38. 1 bus.', row(MS, SU, '16:05', 18, core_to=UP), row(SU, MS, '14:33', 17, knot=UP)),
 sim('423 Tmavý Důl', 120, 'Suchovršice :33 in odd hours, at Úpice :38, by Malé Svatoňovice and Odolov to Tmavý Důl; back :52 in even hours, at Malé Svatoňovice :05, to Suchovršice; 29 minutes each way. 1 bus.',
     row(SU, TD, '15:33', 21, rt=29, knot=UP, core_to=OD), row(TD, SU, '16:52', 28, rt=29, knot=MS, knot_rt=13, knot_at=['17:05'], core_to=UP)),
 sim('423 + 424', 120, 'One round, Tmavý Důl :19 in even hours: Odolov – Malé Svatoňovice – Úpice as 423 (26 minutes), Úpice – Suchovršice – Bohuslavice – Velké Svatoňovice – Malé Svatoňovice as 424 (32 minutes), Odolov – Tmavý Důl as 423 (12 minutes). The number changes at Úpice, most F. L. Riegra and at Malé Svatoňovice. 1 bus.',
     row(TD, UP, '14:19', 22), on('424', UP, MS, 12), on('423', MS, TD, 29)))

CUR = '424'
line(CUR, [UP, 'Velké Svatoňovice, Markoušovice', BH, MS],
 'Úpice – Velké Svatoňovice – Markoušovice – Bohuslavice, three rounds by one bus. The 14:47 the other way round, Úpice – Bohuslavice – Velké Svatoňovice – Malé Svatoňovice, is on the card of 423 (423 + 424, every two hours). Simplified: the real 17:42 also runs the other way round and is back at Úpice at 18:23.',
 sim('424', 480, 'Úpice 12:33, 15:33 and 17:30, Bohuslavice 13:06, 16:00 and 18:00, 26 minutes. The real 12:33 also goes by the Malé Svatoňovice railway station. 1 bus.', row(UP, BH, ['12:33', '15:33', '17:30'], 7), row(BH, UP, ['13:06', '16:00', '18:00'], 10, lay=1)))

# ------------------------------------------------------------------------------------------------ coaches
CUR = '169223'
line(CUR, [PEC, JL, SV, TA, 'Dvůr Králové nad Labem, pošta', HK, PR],
 'Coach Praha – Hradec Králové – Trutnov – Janské Lázně – Pec pod Sněžkou (JAMI LINES), on workdays; at weekends at other times. The 16:20 from Praha runs Monday to Thursday by Hradec Králové; on Friday it goes straight to Dvůr Králové. The 16:45 from Pec is the winter time (3 January to 31 March); in spring and autumn the coach leaves at 17:10.',
 sim('169223', 480, 'Praha, Černý Most 12:40 and 16:20 (178 minutes), Pec 13:17 and 16:15 (163 minutes). 2 buses.', row(PR, PEC, ['12:40', '16:20'], 403), row(PEC, PR, ['13:17', '16:15'], 302)))

CUR = '169230'
line(CUR, [SM, VR, JIL, 'Semily, Terminál', 'Turnov, Terminál u železniční stanice', PR],
 'Coach Praha – Turnov – Semily – Jilemnice – Vrchlabí – Špindlerův Mlýn (Michal Pelc), once a day each way on workdays; other times and more coaches from Friday evening to Sunday.',
 sim('169230', 480, 'Praha, Černý Most 9:45 (145 minutes), Špindlerův Mlýn 13:05 (160 minutes); they repeat at 17:45 and 21:05. 1 bus.', row(PR, SM, '9:45', 101), row(SM, PR, '13:05', 102), window=['9:00', '14:00']))

CUR = '690101'
line(CUR, [PEC, JL, TA, 'Dvůr Králové nad Labem, pošta', HK, PR],
 'Coach Pec pod Sněžkou – Janské Lázně – Trutnov – Dvůr Králové – Hradec Králové – Praha (Trutnovská autobusová doprava), on workdays; at weekends at other times. The 16:50 from Praha does not call at Janské Lázně.',
 sim('690101', 480, 'Pec 12:05 and 14:10 (180 minutes), Praha, Černý Most 14:45 and 16:50 (175 minutes). 3 buses.', row(PEC, PR, ['12:05', '14:10'], 7), row(PR, PEC, ['14:45', '16:50'], 4)))

CUR = '690102'
line(CUR, [TA, NP, JI, PR],
 'Coach Trutnov – Nová Paka – Jičín – Praha (Trutnovská autobusová doprava), on workdays, at weekends at other times: to Praha in the morning, back in the afternoon. The real 9:55 from Trutnov starts at Pec pod Sněžkou at 9:10; that road has 690101 and 410.',
 sim('690102', 480, 'Trutnov 6:55 and 9:55 (132 minutes), Praha, Černý Most 15:55 and 18:05 (134 minutes). The morning coaches repeat at 14:55 and 17:55. 3 buses.', row(TA, PR, ['6:55', '9:55'], 1), row(PR, TA, ['15:55', '18:05'], 2), window=['6:30', '18:30']))

# ------------------------------------------------------------------------------------------------ town lines
CUR = '695211'; HSM, PE, PN = 'Trutnov, Horní Staré Město, hřiště', 'Trutnov, Poříčí, Petříkovická', 'Trutnov, Poříčí, náměstí'
line(CUR, [HSM, TA, PN, PE],
 'Horní Staré Město – bus station – railway station – Poříčí. Simplified: every 20 minutes to Petříkovická; the real minutes drift (from Horní Staré Město mostly :15, :30 and :50), about every third bus turns at Poříčí, náměstí, and one trip each way goes to Porfix (17:20, back 18:10).',
 sim('MHD Trutnov 1', 20, 'Horní Staré Město :10, :30, :50, Petříkovická :00, :20, :40 (at Poříčí, náměstí :05, :25, :45), 23 minutes. 3 buses.', row(HSM, PE, '14:30', 51, core_to=PN), row(PE, HSM, '15:00', 50, knot=PN)))

CUR = '695212'; DOL = 'Trutnov, Dolce točna'
line(CUR, [HSM, TA, 'Trutnov, ZŠ Komenského', 'Trutnov, průmyslová zóna', 'Trutnov, Volanov, točna', DOL],
 'Horní Staré Město – bus station – ZŠ Komenského – Volanov – Dolce, every two hours by one bus. Simplified: the real 15:05 leaves 25 minutes before its slot; the 17:25 and the 18:13 back turn at the průmyslová zóna. The 13:25 to Průmyslová is left out: the stop has the buses back from Dolce.',
 sim('MHD Trutnov 2', 120, 'Horní Staré Město :30 in odd hours (24 minutes), Dolce :04 in even hours by Průmyslová (32 minutes). 1 bus.', row(HSM, DOL, '13:30', 11, core_to='Trutnov, průmyslová zóna'), row(DOL, HSM, '14:04', 14, knot='Trutnov, průmyslová zóna')))

CUR = '695214'; LH = 'Trutnov, Lhota, točna'
line(CUR, [HSM, TA, 'Trutnov, nemocnice', PN, LH],
 'Horní Staré Město – bus station – ZŠ Komenského – hospital – Poříčí – Lhota, hourly. A few real buses turn at Petříkovická instead of Lhota (12:10, 19:05, back 12:18, 15:18), and two run to or from Rýchorská. The short 14:50 from Lhota to Petříkovická is left out.',
 sim('MHD Trutnov 4', 60, 'Horní Staré Město :10 (44 minutes), Lhota :14 (47 minutes). 2 buses.', row(HSM, LH, '15:10', 21, core_to=PN), row(LH, HSM, '16:14', 24, knot=PN)))

CUR = '695215'; LT, VT, RC = 'Trutnov, Libeč, točna', 'Trutnov, Voletiny, točna', 'Trutnov, Poříčí, Růžová cesta'
line(CUR, [TA, RC, VT, LT],
 'Bus station – Růžová cesta – Voletiny – Libeč, the only bus of Růžová cesta, kolonie, Voletiny, točna, Libeč, točna and K Lesu. Simplified to two round trips on the road of the morning buses: the real afternoon trips are pieces (13:00 Benešova – bus station, 14:10 Benešova – Libeč, 14:20 Libeč – Poříčí, 16:25 bus station – Poříčí) run in between by buses of lines 1 and 6.',
 sim('MHD Trutnov 5', 480, 'Bus station 14:00 and 16:25 to Libeč (12 minutes), back 14:20 and 16:40 by Voletiny, točna (22 minutes). 1 bus.', row(TA, LT, ['14:00', '16:25'], 1, core_to=RC), row(LT, TA, ['14:20', '16:40'], 4, core_to=VT)))

CUR = '695216'
line(CUR, [TA, HSM], 'Bus station – Dolní and Horní Staré Město, a shuttle on the road of MHD Trutnov 1. Simplified to every hour; the real buses leave the bus station 13:15, 14:05, 15:25, 15:45, 16:05, 17:00, 17:25 and 19:35, and the 14:56 back starts at Rýchorská.',
 sim('MHD Trutnov 6', 60, 'Bus station :05, Horní Staré Město :55, 8 minutes. 1 bus.', row(TA, HSM, '16:05', 23), row(HSM, TA, '13:55', 26)))

CUR = '695217'
line(CUR, [TA, 'Trutnov, Humlův Kopec', 'Trutnov, Nové Dvory, Dvoračka', 'Trutnov, ZŠ Komenského', 'Trutnov, Bojiště'],
 'A loop from the bus station through Humlův Kopec, Nové Dvory and Výsluní, back past the bus station and round Bojiště. The four real loops, and at 17:10 the loop of line 3, which really runs only round Humlův Kopec.',
 sim('MHD Trutnov 7', 480, 'The loop at 12:55, 13:55, 14:55, 15:55 and 17:10, 50 minutes. 1 bus.', row(TA, TA, ['12:55', '13:55', '14:55', '15:55', '17:10'], 13, core_to='Trutnov, Bojiště'), window=['13:00', '16:00']))

CUR = '695481'; KS, STZ = 'Dvůr Králové nad Labem, kostel', 'Dvůr Králové nad Labem, Strž'
line(CUR, [DKZ, 'Dvůr Králové nad Labem, 5. května', KS, STZ],
 'Railway station – náměstí – kostel – Strž by one bus. The real buses leave the railway station every 40 minutes from 14:03 and end at Strž, at the church, at the ZOO (15:23) or at the hospital (18:03). Simplified: every bus goes to Strž; the ZOO has 415, 462 and 975, the hospital MHD Dvůr Králové 2.',
 sim('MHD Dvůr Králové 1', 40, 'Railway station 14:03, 14:43, 15:23, 16:03 …, Strž 14:17, 14:57, 15:37, 16:17 …, 11 and 13 minutes. 1 bus.', row(DKZ, STZ, '14:03', 72, core_to='Dvůr Králové nad Labem, obecní domy'), row(STZ, DKZ, '14:17', 49, knot='Dvůr Králové nad Labem, obecní domy')))

CUR = '695482'; ZI = 'Dvůr Králové nad Labem, Žireč'
line(CUR, [ZI, 'Dvůr Králové nad Labem, 17. listopadu', 'Dvůr Králové nad Labem, nemocnice', KS],
 'A loop from Žireč through the town (17. listopadu, hospital, church, Strž) and back to Žireč. The real loops leave Žireč at 14:03, 15:03 and 16:03. The other three stand for parts of a loop: 13:35 bus station – Žireč, 17:13 from the bus station round to Žireč, 17:49 Žireč – bus station.',
 sim('MHD Dvůr Králové 2', 480, 'The loop from Žireč at 13:03, 14:03, 15:03, 16:03, 17:04 and 17:49, 42 minutes, by the cemetery as the 15:03. 1 bus.', row(ZI, ZI, ['13:03', '14:03', '15:03', '16:03', '17:04', '17:49'], 33, core_to='Dvůr Králové nad Labem, 17. listopadu'), window=['13:30', '16:30']))

CUR = '696001'; SB, P2 = 'Špindlerův Mlýn, Špindlerova bouda', 'Špindlerův Mlýn, Parkoviště P2 - Hromovka a Svatý Petr'
line(CUR, [P2, 'Špindlerův Mlýn, Medvědí koleno', SB], 'Winter line, 12 December to 29 March: hourly from the P2 car park to Špindlerova bouda, until 16:30 up and 17:00 down. Some morning buses start at Labská.',
 sim('696001', 60, 'P2 :30 up to Špindlerova bouda (22 minutes), down :00 (17 minutes). 1 bus.', row(P2, SB, '14:30', 13), row(SB, P2, '15:00', 14)))

CUR = '696003'
line(CUR, [P2, 'Špindlerův Mlýn, Bedřichov, Montana', 'Špindlerův Mlýn, centrum - Lomnice'],
 'Ski bus 1, 12 December to 29 March: a loop from the P2 car park through Bedřichov, the centre and Svatý Petr, until about 17:40. Simplified: every 80 minutes; the real loops leave every 75 minutes (12:45, 14:00, 15:15, 16:30).',
 sim('Skibus 1', 80, 'The loop from P2, 70 minutes: 12:40, 14:00, 15:20, 16:40. 1 bus.', row(P2, P2, '14:00', 11, core_to='Špindlerův Mlýn, centrum - Lomnice')))

CUR = '695901'; P3 = 'Špindlerův Mlýn, Parkoviště P3 - Medvědín'
line(CUR, [P3, 'Špindlerův Mlýn, Svatý Petr, točna'],
 'Ski bus 2, 12 December to 14 March: a loop from the P3 car park to Svatý Petr and Stoh, until about 17:30. Simplified: every 45 minutes; the real 15:10 leaves 10 minutes after its slot and the last bus, 17:00, ends in the centre.',
 sim('Skibus 2', 45, 'The loop from P3, 29 minutes: 12:45, 13:30, 14:15, 15:00, 15:45, 16:30. 1 bus.', row(P3, P3, '12:45', 13, core_to='Špindlerův Mlýn, Svatý Petr, točna')))

CUR = '695902'; LB, PT = 'Špindlerův Mlýn, Labská', 'Špindlerův Mlýn, parkovací terminál'
line(CUR, [LB, P2, P3, PT],
 'Ski bus 3, 12 December to 14 March: Labská – parking terminal – Hromovka – P3 and back by Hromovka to the parking terminal, then the same way back to Labská, until about 16:30.',
 sim('Skibus 3', 60, 'Labská :55, parking terminal :25, 24 minutes each. 1 bus.', row(LB, PT, '13:55', 19, core_to=P3), row(PT, LB, '14:25', 21, core_to=P3)))

UNMODELLED = {
 '695213': 'One loop in the afternoon, 17:10 from the bus station round Humlův Kopec and Výsluní. It is a slot of MHD Trutnov 7.',
 '330801': 'Praha – Jičín – Vrchlabí – Janské Lázně – Pec pod Sněžkou – Malá Úpa: nobody has recorded a coach on it since August 2021, so it seems not to run any more.',
 '696002': 'Two morning trips (6:25 and 7:05), nothing in the afternoon. All its stops are on the ski buses.'}
EXCEPTIONS = {
 'Kuks, parkoviště': 'One trip to it (451, 13:40 from Dvůr Králové, 17. listopadu) and one from it (7:26). The stop on the main road (Kuks, odbočka) has 410 and 451.',
 'Dvůr Králové nad Labem, Raisova garáže': 'One trip a day, the 6:55 of MHD Dvůr Králové 2 from Žireč. The stops next to it (Jaroměřská, 5. května) have buses.',
 'Kopidlno, náměstí': 'Only the coach 330801, which is left out, stopped there on this page. The stop has 154 (Hradecko · Jičínsko).',
 'Libotov, Malý Libotov': 'One trip, the 16:00 of 417. The stop has 107 (Hradecko · Jičínsko) all afternoon.',
 'Lužany, u křížku': 'Only the 14:30 of 406 from Nová Paka stops there. These stops have 507 (Hradecko · Jičínsko) all afternoon.',
 'Lužany, obecní úřad': 'Only the 14:30 of 406 from Nová Paka stops there. These stops have 507 (Hradecko · Jičínsko) all afternoon.',
 'Úlibice, hostinec': 'Only the 14:30 of 406 from Nová Paka stops there. These stops have 507 (Hradecko · Jičínsko) all afternoon.'}
CHECKS = [
 ['Dvůr Králové, bus station', 'The bus station is being rebuilt, until about summer or autumn 2027. Until then "autobusová stanice" is a temporary place in Dobrovského street, and 17. listopadu is a second stop. 407, 410, 413, 414, 415, 417, 419, 451, 462, 522, 975 and MHD Dvůr Králové 2 are typed as they run now.',
  'after the works: the buses use the new bus station again, 17. listopadu goes from these lines (415 and MHD 2 keep it), and some minutes move by 1 to 8.'],
 ['401', 'The 15:07 from Žacléř (by Královec to Bernartice, then straight to Trutnov) has no slot; the ring bus reaches Trutnov in the same minutes. No real bus runs the ring through Poříčí at 19:13.', 'the 15:07 as a fifth row of 401 Křenov, empty back to Žacléř, no bus more.'],
 ['402', 'Typed every 90 minutes; the 16:05 and 17:35 are exact. The real 12:05 from Trutnov and 12:47 from Pilníkov leave 30 minutes from a slot, the 16:38 and 18:08 back from Horní Staré Buky 21 minutes before theirs. No real bus at 13:05 and 19:05 from Trutnov.', 'the four real departures from Trutnov, every 480, each going back when it is ready, also 1 bus.'],
 ['406', 'Typed every 90 minutes. The real 12:40 and 14:38 from Trutnov and the 13:34, 14:32 and 17:32 from Jičín are about 30 minutes from a slot of the long line; between Nová Paka and Jičín the short buses keep them.', 'the real minutes, every 480 with five times each way, 4 buses instead of 3.'],
 ['407 + 451', 'The run-on is marked only from Jaroměř to Trutnov; the other way the real 451 (14:10, 16:20, 18:55) does not wait for 407. The real 18:55 to Jaroměř leaves at 18:16 here and the 16:50 of 407 from Trutnov at 16:35.', '407 every 60 and 451 apart on its real minutes, 3 buses instead of 4, without the run-on.'],
 ['410', 'Typed every two hours to Pec. The real 12:26 and 18:33 from Hradec Králové and the 17:32 from Pec end at Trutnov; the 13:40 and 16:55 from Hradec Králové to Dvůr Králové have no slot (buses going home). No real bus leaves Pec at 19:18.', 'the real minutes and ends, two lines every 480, 5 buses instead of 3.'],
 ['413', 'The real 15:45 from Hostinné leaves at 16:15 here, and the short buses 12:15 and 18:15 from Hostinné have no real one (451 passes at 14:10). The 12:50 of 451 from Hradec Králové to Vrchlabí has no slot (a bus going home).', 'the short trips on a line of their own every 240 (Vrchlabí 13:45 and 17:45, Hostinné 15:45), exact, 3 buses instead of 2, without the 15:50 from Vrchlabí.'],
 ['415', 'Typed every three hours each way round. The real 16:50 leaves at 17:20 here, the 12:30 at 12:20, the 18:05 at 18:20.', 'the real minutes, every 480, 1 bus, without the 18:05.'],
 ['419', 'Typed every 90 minutes. The real 12:43 and the 13:07 back leave 20 minutes before their slots. No real bus at 19:03 and, back, at 17:56 and 19:26.', 'the four real departures from Dvůr Králové, every 480, each going back when it is ready, also 1 bus.'],
 ['423 + 424', 'The round is typed every two hours; the real one runs once (14:19). The real 15:40 from Tmavý Důl has only the 14:52 and the 16:19 here. 423 to Suchovršice and Malé Svatoňovice is hourly; no real bus at 12:05 and 14:05 from Malé Svatoňovice and at 12:33 and 19:33 from Suchovršice.', 'every 423 only to Malé Svatoňovice, every 60, 3 buses instead of 4, but then no bus runs straight from Úpice to Odolov and Tmavý Důl.'],
 ['301', 'Trutnov – Náchod is typed every two hours; the real bus runs it once each way (14:40, 15:05). The real 14:15 from Trutnov is 25 minutes from a slot, the 13:42 and 14:17 from Úpice are 16 to 19 minutes from one. The real 12:35 from Trutnov to Maršov (Úpice 13:02) and the 13:21 back have no slot of their own; the nearest buses are 50 minutes away (the 13:52 of 422 from Úpice, the 12:31 from Maršov). The 14:53 Rtyně – Červený Kostelec has no slot (300 runs there every hour).',
  'Trutnov – Náchod only once every 480 (also 2 buses) and one more line Trutnov – Úpice in its hours, 5 buses instead of 3.'],
 ['453', 'Every bus runs on to Malá Úpa. Of the eight trips from 12:00 to 20:00 one out (16:10) and two back (16:21, 18:21) really do; the other five turn at Pec. The 16:15 from Svoboda has no real bus. The real 19:35 from Pec to Janské Lázně has the 19:18 of 410.', 'all buses turn at Pec, also 2 buses, but the three trips lose their end.'],
 ['455', 'Typed every two hours. The real 16:00 leaves at 16:30 here, the 17:35 at 18:30, and the 16:30 back from Dolní Kalná at 15:50.', 'the real minutes and ends, two lines every 480 (to Zadní Ždírnice and to Dolní Kalná), 2 buses instead of 1.'],
 ['462', 'The 17:40 from Dvůr Králové has no real bus: the real 16:45 from Hostinné ends at Mostek.', 'every 120, Hostinné :45 and Dvůr Králové :35, 1 bus instead of 2; the real 14:52 from Dvůr Králové then leaves at 15:35.'],
 ['522', 'Lanžov has a bus every two hours each way; really one each way (12:30 and 14:35). The real 14:35 and 16:35 from Dvůr Králové and the 12:35 and 16:35 from Hořice do not go by Lanžov. The short trips Hořice 14:10, 17:23, 18:23 and Miletín 14:27 are 12 to 25 minutes from a slot.', 'every bus by the straight road every 60, and Lanžov on its real minutes every 480, 3 buses instead of 2.'],
 ['169223', 'The 16:45 from Pec (30 minutes after the 16:15) has no slot: three coaches go to Praha in the afternoon and two come back.', 'with the 16:45 and the 10:55 from Praha, 4 buses instead of 2.'],
 ['MHD Trutnov 1', 'Every 20 minutes both ways: 24 buses each way from 12:00 to 20:00, really 16 to Poříčí and 19 back. All real buses are within 10 minutes of a slot.', 'every 30, 2 buses instead of 3; three real buses from Poříčí then have no slot.'],
 ['MHD Vrchlabí', 'The line to odbočka Strážné runs every 90 minutes. The real 14:10 and 16:00 from Harta and the 14:50 and 16:35 back are 25 to 30 minutes from a slot.', 'the real minutes, every 480 with five times each way, 3 buses instead of 1.'],
 ['Ski buses', 'They run until about 17:30 in the season (Skibus 1 and 696001 to 29 March, Skibus 2 and 3 to 14 March). The game runs them all day, all year.', 'take the four lines out in summer.']]
STATE = [
 ['in', 'Dvůr Králové nad Labem: bus station rebuilt', 'Until about summer or autumn 2027 the buses leave from Dobrovského street and most of them also call at 17. listopadu. Modelled as it runs.'],
 ['in', 'Winter season', 'The Špindlerův Mlýn lines run from 12 December 2026: Skibus 2 and 3 to 14 March 2027, 696001 and Skibus 1 to 29 March 2027. Of the other lines only one coach differs: 169223 leaves Pec at 16:45 in January to March (and July, August), otherwise at 17:10.'],
 ['out', 'Lines of other pages in these towns', '405 is on Mladoboleslavsko, 425 on Nymbursko, 107, 520, 530 and 536 on Hradecko · Jičínsko, 300, 312, 314, 341, 351, 371 + 408, 411 and 421 on Náchodsko. The lines from Semily, Jilemnice and Liberec (941, 949, 960, 963, 964, 965) are not on a page yet.'],
 ['in', 'Timetables valid from 13 December 2026', 'Every other line runs its regular timetable, but for the coach 690102: until 30 June 2027 it leaves out Jičín, Nové Město, Lidické nám. (Ruská street is rebuilt).']]

c['lines'] = LINES; c['unmodelled'] = UNMODELLED; c['coverage_exceptions'] = EXCEPTIONS; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(not g.get('untimed') for x in LINES.values() for s in x['sim'] for g in s['legs']))

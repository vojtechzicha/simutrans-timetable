"""The line designs of the Rychnovsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Redesigned by hand on 22 Dec 2026 on the timetable of Tue 12 Jan 2027 (simplified cards: one pair of ends = two rows, a plain interval where 4 or more trips run each way or the
real trips keep one, else the real minutes every 480); the reasoning is in method-check-2026-12-22.md. Stop names are found by substring among the line's own stops, so a renamed
stop stops the run. A trip is named by its first departure 'H:MM', with '@start' where two trips leave in the same minute, or by (licence, number): trip numbers repeat across the
licences of a line. Edit and rerun scripts/run.py."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
JOIN_313_330 = True          # the through join 313 + 330 (4 marked links 12:00-20:00) is typed here, 313 being the longer part; False = the page Nachodsko types it and 313 is left to it
CROSS = {'330': '../nachodsko/data/derived/trips.json'} if JOIN_313_330 else {}
for L_, p_ in CROSS.items(): T[L_] = json.load(open(lib.rel(p_), encoding='utf-8'))[L_]
for tr_ in T.values():
    for t in tr_: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(k, L=None):
    """one real trip of line L: 'H:MM' (its first departure), 'H:MM@start stop' or (licence, number)"""
    if isinstance(k, tuple): hit = [t for t in T[L or CUR] if (t['lic'], t['sp']) == k]
    else:
        dep, _, fr = k.partition('@'); hit = [t for t in T[L or CUR] if hm(t['dep']) == dep and fr in t['S'][0]]
    assert len(hit) == 1, f'{L or CUR} trip {k}: {[(t["lic"], t["sp"], t["S"][0]) for t in hit]}'
    return hit[0]
def seg(k, fr, to, L=None):
    """stops and running time of a real trip between two of its stops (first call at fr, last call at to)"""
    t = trip(k, L); i = t['S'].index(S(fr, L)); j = len(t['S']) - 1 - t['S'][::-1].index(S(to, L)); assert i < j, (L or CUR, k, fr, to)
    return t['S'][i:j + 1], t['times'][j] - t['times'][i]
def road(*parts, L=None, wait=0):
    """a road put together from real trips that meet at a stop: (trip, from, to), ...; wait = minutes at the joints"""
    st, rt = [], wait
    for k, a, b in parts:
        s, m = seg(k, a, b, L); assert not st or st[-1] == s[0], (L or CUR, st[-1], s[0]); st += s[1:] if st else s; rt += m
    return st, rt
def at_(k, stop, L=None):
    t = trip(k, L); return t['times'][t['S'].index(S(stop, L))]
def leg(fr, to, at, path, L=None, knot=None, lay=2, core_to=None, via=(), notvia=(), lines=None, free=False, knot_rt=None, **k):
    """one row: at = its minute(s) 'H:MM' at fr; path = the real trip whose stops and running time it has, or a road(); knot: the line's trips are read at this stop on the way"""
    st, rt = path if isinstance(path, tuple) and isinstance(path[0], list) else seg(path, fr, to, L)
    at = [at] if isinstance(at, str) else list(at); assert len(at) <= 8 and len(set(at)) == len(at), (L or CUR, fr, at)
    f_, t_ = (fr, to) if free else (S(fr, L), S(to, L))     # free: the ends are stops of another line (the way to and from the road)
    assert st[0] == f_ and st[-1] == t_, (L or CUR, fr, to, st[0], st[-1])
    d = dict(fr=f_, to=t_, stops=st, rt=rt, lay=lay, **k)
    if knot:
        kr = knot_rt if knot_rt is not None else at_(path, knot, L) - at_(path, fr, L)          # the first call at the knot (a loop passes it twice)
        d.update(knot=S(knot, L), knot_rt=kr, knot_at=[hm(lib.tmin(x) + kr) for x in at])
    else: d['at'] = at
    if core_to: d['core_to'] = S(core_to, L)
    if via: d['via'] = [S(v, L) for v in via]
    if notvia: d['notvia'] = [S(v, L) for v in notvia]
    if lines or L: d['lines'] = list(lines or [L])
    return d
def ex(fr, to, trips, path=None, L=None, **k):
    """one row on the real minutes of the trips named (their times at fr); stops and running time of path (default the first)"""
    own = k.pop('own', False); at = [hm(at_(x, fr, L)) for x in trips]
    return leg(fr, to, at, path or trips[0], L=L, **({'only': at} if own else {}), **k)
def join(*parts, wait=0):
    """(stops, minutes) of a road made of pieces (trip, from, to, line)"""
    st, rt = [], wait
    for k, a, b, L in parts:
        q, m = seg(k, a, b, L); assert not st or st[-1] == q[0], (st[-1], q[0]); st += q[1:] if st else q; rt += m
    return st, rt
def run_on(L, fr, to, k, real):
    """a leg on which the bus runs straight on under another number: no time at its first stop"""
    st, rt = seg(k, fr, to, L); return dict(fr=S(fr, L), to=S(to, L), stops=st, rt=rt, lines=[L], untimed=True, board=True, note=f'numbered {L} from here, the real {real}')
def empty(a, b, rt): return dict(fr=a, to=b, stops=[a, b], rt=rt, note='empty, no stops on the way', untimed=True, empty=True)
def sim(name, every, why, *legs, window=None): return dict(name=name, every=every, legs=list(legs), why=why, **({'window': window} if window else {}))
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[S(x, L) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

RZ, RS, RN = 'Rychnov nad Kněžnou, železniční stanice', 'Rychnov nad Kněžnou, střed', 'Rychnov nad Kněžnou, nemocnice'
DB, OP, CM = 'Dobruška, autobusová stanice', 'Opočno, náměstí', 'České Meziříčí, autobusová stanice'
HK, KO, CA = 'Hradec Králové, Terminál HD', 'Kostelec nad Orlicí, náměstí', 'Častolovice, železniční stanice'
TZ, TN, KH = 'Týniště nad Orlicí, železniční stanice', 'Týniště nad Orlicí, náměstí', 'Týniště nad Orlicí, Křivice, hostinec'
DZ, DN = 'Deštné v Orlických horách, Zákoutí hotel Orlice', 'Deštné v Orlických horách, Národní dům'
RO, NZ = 'Rokytnice v Orlických horách, železniční stanice', 'Nové Město nad Metují, železniční stanice'
KS, VN, ZA, SN = 'Kvasiny, Škoda Auto', 'Vamberk, náměstí', 'Žamberk, autobusové nádraží', 'Solnice, náměstí'

# ------------------------------------------------------------------------------------------------ Dobruška
CUR = '111'
line(CUR, [DB, OP, CM, HK],
 'Dobruška – Opočno – České Meziříčí – Jílovice – Hradec Králové, once an hour. Simplified: the real bus skips a few hours from Dobruška.',
 sim('111', 60, 'Every 60, 3 buses: Dobruška :23 to Hradec Králové, 60 minutes; Hradec Králové :30 back, 67 minutes.',
     leg(DB, HK, '12:23', '12:23', knot=CM), leg(HK, DB, '12:30', '12:30')))

CUR = '263'; CS = 'Česká Skalice, náměstí'
line(CUR, [DB, OP, CM, 'Velká Jesenice, škola', CS],
 'Dobruška – Opočno – České Meziříčí – Velká Jesenice – Česká Skalice, every two hours, both ends at about the same minute. The 15:10 by Pohoří and its railway halt is a line of its own; the real bus runs on from '
 'České Meziříčí as 111 to Hradec Králové, and that run-on is not typed.',
 sim('263', 120, 'Every 120, 2 buses: Dobruška :35 in even hours by Opočno, railway station to Česká Skalice, 47 minutes; Česká Skalice :37 in even hours back, 48 minutes.',
     leg(DB, CS, '14:35', '14:35', notvia=['Pohoří, kovárna']), leg(CS, DB, '14:37', '16:37', notvia=['Pohoří, kovárna'])),
 sim('263 Pohoří + 338', 480, 'Every 480 on the real minutes, 1 bus: Dobruška 15:10 by Opočno and Pohoří to České Meziříčí, 22 minutes; České Meziříčí 15:34 by Pohoří and Pulice back, 21 minutes, on the road of the real morning bus; Nové Město, Na Rychtě 12:37 as 338 by Městec, Skršice and Černilov to Hradec Králové, 73 minutes; then empty to Dobruška, 45 minutes. The 15:34 has no real bus; the bus runs empty from Dobruška to Nové Město.',
     ex(DB, CM, ['15:10'], via=['Pohoří, kovárna']), leg(CM, DB, '15:34', '6:32', via=['Pohoří, kovárna']), ex('Nové Město nad Metují, Na Rychtě', HK, ['12:37'], L='338'), empty(HK, DB, 45)))
CUR = '338'; line(CUR, ['Nahořany, Městec', 'České Meziříčí, Skršice, točna', HK], 'Two trips a day, both one way. The 12:37 from Nové Město to Hradec Králové is on card 263, line 263 Pohoří + 338; the 4:55 from České Meziříčí to Nové Město is left off.')

CUR = '262'; OO = 'Olešnice v Orlických horách, náměstí'; NH = 'Nový Hrádek, náměstí'
line(CUR, [DB, NH, OO],
 'Dobruška – Val – Ohnišov – Nový Hrádek – Sněžné – Olešnice, once an hour. Every bus goes by Sněžné, Horalka both ways; really that is the road of the 17:42 out and the 12:31 back, '
 'and the other buses back leave Olešnice eight minutes later and skip Sněžné. The 308 from Náchod runs on from Nový Hrádek at 15:26; that run-on is not typed.',
 sim('262', 60, 'Every 60, 2 buses: Dobruška :42 to Olešnice, 46 minutes; Olešnice :31 back, 47 minutes. From Nový Hrádek (:51) to Dobruška the bus is on the real minutes.',
     leg(DB, OO, '17:42', '17:42'), leg(OO, DB, '12:31', '12:31', knot=NH)))

CUR = '264'
line(CUR, [HK, 'Třebechovice pod Orebem, Masarykovo náměstí', DB, DZ],
 'Hradec Králové – Třebechovice – Opočno – Dobruška – Kounov – Deštné, every two hours, with the real buses in between on two lines of their own, 264 Dobruška and 264 Deštné. Buses sleep at Dobruška and Deštné, so in the afternoon more of them come out of Hradec Králové '
 '(6) than go back (3).',
 sim('264', 120, 'Every 120, 2 buses: Hradec Králové :47 in even hours to Deštné, 98 minutes; Deštné :36 in even hours back, 88 minutes.',
     leg(HK, DZ, '14:47', '14:47@Hradec', core_to=DB), leg(DZ, HK, '14:36', '14:36', core_to=DB)),
 sim('264 Dobruška', 480, 'Every 480 on the real minutes, 1 bus: Hradec Králové 15:47 and 18:10 to Dobruška, 51 minutes, every bus by Vysoký Újezd, as the real 18:10; Dobruška 14:15 and 17:20 back, 45 minutes.',
     ex(HK, DB, ['15:47', '18:10'], '18:10', notvia=[DZ]), ex(DB, HK, ['14:15', '17:20'], '17:20', notvia=[DZ])),
 sim('264 Deštné', 480, 'Every 480 on the real minutes, 1 bus: Hradec Králové 13:47 to Deštné, 98 minutes (Dobruška 14:47); Deštné 15:36 to Dobruška, 37 minutes; Dobruška 16:47 to Deštné, 38 minutes; Deštné 17:36 to Hradec Králové, 88 minutes. '
     'The 16:47 has no real bus, and the real 17:36 ends at Dobruška.',
     leg(HK, DZ, '13:47', '14:47@Hradec', core_to=DB), ex(DZ, DB, ['15:36'], notvia=[HK]), leg(DB, DZ, '16:47', '14:47@Dobruška', notvia=[HK]), leg(DZ, HK, '17:36', '14:36', core_to=DB)))

CUR = '267'
line(CUR, [DB, 'Val, střed', 'Nové Město nad Metují, náměstí Republiky', NZ],
 'Two trips each way between Dobruška and Nové Město by Val. The 13:42 ends at Nové Město, náměstí Republiky and runs on as 330 at 14:02; the 14:15 starts at Slza as the run-on of a 333 from Česká Skalice. Both run-ons happen once a day and are not typed.',
 sim('267', 480, 'Every 480 on the real minutes, 1 bus: Dobruška 13:42 and 15:25, 21 minutes; Nové Město, railway station 12:40 and 14:17 back, 23 minutes.',
     leg(DB, NZ, ['13:42', '15:25'], '15:25', core_to='Nové Město nad Metují, náměstí Republiky'), ex(NZ, DB, ['12:40', '14:15'])))

CUR = '313'; JT, JP, NR = 'Jaroměř, Terminál HD', 'Jaroměř, pod náměstím', 'Nové Město nad Metují, náměstí Republiky'
M313 = sim('313 České Meziříčí', 480, 'Every 480, 1 bus: Jaroměř, pod náměstím 14:24 and 16:20 to České Meziříčí, 30 minutes; České Meziříčí 14:56 and 16:52 back, 36 minutes. The real 16:20 ends at Jasenná, and the 16:52 '
           'brings its bus back.',
           ex(JP, CM, ['14:24', '16:20'], '14:24', own=True, core_to='Jasenná, točna'), leg(CM, 'Jaroměř, Husova', ['14:56', '16:52'], '14:56', only=['14:56', '16:52']))
line(CUR, [DB, OP, CM, 'Jasenná, škola', JT, JP],
 'Dobruška – Opočno – České Meziříčí – Jasenná – Jaroměř and on as 330 to Nahořany and Nové Město, every two hours; passengers stay on at Jaroměř, where the number changes. The real buses run '
 'through at 14:30 to Nové Město and at 15:25 and 19:25 to Dobruška; at the other hours they are two buses at the same minutes. Every bus from Nové Město goes on from pod náměstím as 313 to Terminál HD (:30), so nobody changes for the station. The 14:24 from Jaroměř comes from Hořičky as 314 and the 16:20 from Zvole as 330; those run-ons are not typed.',
 sim('313 + 330', 120, 'Every 120, 3 buses: Dobruška :40 in odd hours as 313 to Jaroměř, Terminál HD, 49 minutes, on at :30 as 330 to Nové Město, náměstí Republiky, 40 minutes; Nové Město :50 in even '
     'hours as 330 to Jaroměř, pod náměstím, 33 minutes, on at :25 as 313 to Dobruška, 55 minutes. Both stops at Jaroměř are on the way, so they are typed on the real minute (no − 1). Apart the two lines need 4 buses.',
     leg(DB, JT, '15:40', '15:40'), leg(JT, NR, '14:30', '16:30', L='330', core_to='Nahořany, Městec', lay=1, tp=True),
     leg(NR, JP, '14:50', '14:50', L='330'), leg(JP, DB, '15:25', '15:25', knot='Jaroměř, Husova', core_to=CM, tp=True, skip=['14:24'])), M313) if JOIN_313_330 else line(CUR, [DB, OP, CM, 'Jasenná, škola', JT, JP],
 'The buses between Dobruška and Jaroměř run on as 330 to Nové Město: they are on card 330 of Náchodsko. Here only the afternoon round Jaroměř – České Meziříčí.', M313)

CUR = '331'
line(CUR, [NZ, 'Sedloňov, obecní úřad', DZ],
 'Nové Město – Ohnišov – Bačetín – Bystré – Sedloňov – Deštné, once an hour. Every bus goes by Dobřany; really about every other one does. The 12:55, which really starts at Dobřany, has no slot of its own. The 14:33 from Náchodská is a 337 from Dobruška running on; that run-on is not typed.',
 sim('331', 60, 'Every 60, 2 buses: Nové Město, railway station :39 to Deštné, 51 minutes; Deštné :33 back, 52 minutes.',
     leg(NZ, DZ, '16:39', '16:39'), leg(DZ, NZ, '17:33', '17:30')))

CUR = '309'; NA, PN = 'Náchod, autobusová stanice', 'Provodov-Šonov, Provodov, náves'
line(CUR, [RZ, SN, DB, 'Nové Město nad Metují, Na Rychtě', NA],
 'Rychnov – Solnice – Bílý Újezd – Dobruška – Nové Město – Náchod, run by two operators in one timetable. The line runs every 40 minutes, as often as the real buses, which leave at :03 and '
 ':33 or near it from Rychnov and at uneven minutes from Náchod. The buses through Provodov and Šonov and the shift bus past Škoda Auto in Kvasiny are lines of their own.',
 sim('309', 40, 'Every 40, 4 buses: Rychnov 12:03, 12:43, 13:23 … to Náchod, 77 minutes; Náchod 12:02, 12:42, 13:22 … back, 75 minutes.',
     leg(RZ, NA, '12:03', '17:03', core_to=DB, notvia=[KS, PN]), leg(NA, RZ, '12:42', '15:40', notvia=[KS, PN])),
 sim('309 Provodov', 480, 'Every 480 on the real minutes, 2 buses: Rychnov 14:39 and 16:34 by Šonov, Provodov and Vysokov to Náchod, 86 minutes; Náchod 16:15 and 18:22 back the same way, 80 minutes. The 18:22 has no real bus.',
     ex(RZ, NA, ['14:39', '16:34'], '16:34', via=[PN], notvia=[KS]), leg(NA, RZ, ['16:15', '18:22'], '16:15', via=[PN], notvia=[KS])),
 sim('309 Škoda', 480, 'Every 480 on the real minutes, 1 bus: Náchod 12:07 by Vysokov, Provodov and Kvasiny, Škoda Auto (13:30) to Rychnov, 96 minutes; Rychnov 14:12 by Škoda Auto (14:25) to '
     'Náchod, 85 minutes.',
     ex(NA, RZ, ['12:07'], via=[KS]), ex(RZ, NA, ['14:12'], via=[KS])))

# ------------------------------------------------------------------------------------------------ Rychnov nad Kněžnou
CUR = '201'; RJ = 'Javornice, škola'
line(CUR, [RN, RZ, RJ, RO],
 'Rychnov – Javornice – Rokytnice, once an hour, in turn by two roads: by Slatina and by Pěčín. Each road is a line of its own every two hours. The real 14:10 from Rokytnice by Javornice, Přím goes here at 14:05 by Slatina. The 15:15 from Rokytnice goes to Nebeská Rybná and '
 'runs on as 205 to Rychnov: line 201 + 205 on card 205.',
 sim('201', 120, 'By Slatina, every 120, 1 bus: Rychnov, hospital :14 in odd hours to Rokytnice, 46 minutes; Rokytnice :05 in even hours back, 40 minutes.',
     leg(RN, RO, '15:14', '15:14', via=['Slatina nad Zdobnicí, škola']), leg(RO, RN, '16:05', '16:05', via=['Slatina nad Zdobnicí, škola'])),
 sim('201 Pěčín', 120, 'By Javornice, Staňky and Pěčín, every 120, 1 bus: Rychnov, hospital :10 in even hours to Rokytnice, 40 minutes; Rokytnice :05 in odd hours back, 36 minutes.',
     leg(RN, RO, '16:10', '16:10', via=['Pěčín, most']), leg(RO, RN, '17:05', '17:05', via=['Pěčín, most'])))

CUR = '202'
line(CUR, [RN, RZ, 'Slatina nad Zdobnicí, škola', ZA],
 'Rychnov – Javornice – Slatina – Žamberk, every 90 minutes. Simplified: the real buses leave about once an hour, but not in every hour (5 each way in the afternoon).',
 sim('202', 90, 'Every 90, 1 bus: Rychnov, hospital 12:57, 14:27, 15:57 … to Žamberk, 43 minutes; Žamberk 12:12, 13:42, 15:12 … back, 43 minutes. The bus turns in 2 minutes at both ends.',
     leg(RN, ZA, '12:57', '14:42', knot=RZ), leg(ZA, RN, '13:42', '14:38', core_to=RZ)))

CUR = '203'; BP = 'Borovnice, Přestavlky'
line(CUR, [RS, VN, 'Potštejn, cukrárna', BP],
 'Rychnov – Vamberk – Potštejn – Sudslava – Lhoty – Borovnice, every two hours.',
 sim('203', 120, 'Every 120, 1 bus: Rychnov, centre :10 in even hours to Borovnice, Přestavlky, 48 minutes; Přestavlky :01 in odd hours back, 49 minutes.',
     leg(RS, BP, '14:10', '14:10', knot=VN), leg(BP, RS, '15:01', '15:01', core_to=VN)))

CUR = '204'; OL = 'Osečnice, Lomy'; SK = 'Skuhrov nad Bělou, nákupní středisko'; BR = 'Skuhrov nad Bělou, Brocná'
K260 = seg('14:32', SN, SK, '204')[1]; R260 = join(('14:32', SN, SK, '204'), ('14:04', SK, BR, '260'), ('14:13', BR, SN, '260'), wait=1)
line(CUR, [RZ, SN, SK, OL],
 'Osečnice – Skuhrov – Kvasiny – Solnice – Rychnov and on as 225 by Kostelec to Častolovice, every two hours; passengers stay on at Rychnov, centre, where the number changes, as on the real 16:05 from '
 'Osečnice. The round Solnice 14:32 – Osečnice – 14:57 back is a line of its own with the 14:04 of 260 from Skuhrov by Brocná to Solnice.',
 sim('204 + 225', 120, 'Every 120, 2 buses: Osečnice, Lomy :05 in even hours as 204 to Rychnov, centre, 34 minutes, on at :43 as 225 to Častolovice, 30 minutes; Častolovice :48 in odd hours as 225 to '
     'Rychnov, railway station, 28 minutes; Rychnov, railway station :07 in odd hours as 204 to Osečnice, Lomy, 38 minutes. The stop at Rychnov, centre is on the way, so it is typed on the real minute (no − 1).',
     leg(OL, RS, '16:05', '16:05', core_to=SK), leg(RS, CA, '16:43', '16:43', L='225', core_to='Lupenice, horní', notvia=[SK], tp=True),
     leg(CA, RZ, '15:48', '15:48', L='225', notvia=[SK]), leg(RZ, OL, '17:07', '15:15', knot=SN, core_to='Osečnice')),
 sim('204 + 260', 480, 'Every 480 on the real minutes, 1 bus: Solnice ' + hm(844 - K260) + ' as 260 by Skuhrov (14:04) and Brocná back to Solnice, ' + str(R260[1]) + ' minutes; Solnice 14:32 as 204 to Osečnice, Lomy, 25 minutes, and at once back (14:57), 23 minutes. Really the 14:04 starts at Skuhrov.',
     leg(SN, SN, hm(844 - K260), R260, L='260', free=True, knot=SK, knot_rt=K260), ex(SN, OL, ['14:32']), ex(OL, SN, ['14:57'], lay=0)))

CUR = '205'; ZH, NK = 'Zdobnice, hotel', 'Rokytnice v Orlických horách, Nebeská Rybná, konečná'
line(CUR, [RS, 'Liberk, Bělá', 'Zdobnice, Souvlastní', ZH],
 'Rychnov – Liberk – Nebeská Rybná – Zdobnice on the real minutes: three rounds out by Jahodov and back by Javornice, Jaroslav, and the 17:15 out by Jaroslav. One bus comes from Rokytnice as 201 and runs on at Nebeská Rybná '
 'as 205 by Kunčina Ves, Kovárna; passengers stay on. The real 11:55 also turns off to Kunčina Ves, Kovárna and to Liberk, Hláska (12:31); here 206 stops at Hláska.',
 sim('205', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, centre 13:02, 15:10 and 18:50 by Jahodov to Zdobnice, hotel, 62 minutes; Zdobnice 11:55, 14:08 and 16:17 back to the railway station, 37 minutes. The 18:50 brings the bus for the 11:55.',
     leg(RS, ZH, ['13:02', '15:10', '18:50'], '15:10', via=['Jahodov, křižovatka']), ex(ZH, RZ, ['11:55', '14:08', '16:17'], '14:08')),
 sim('201 + 205', 480, 'Every 480 on the real minutes, 1 bus: Rokytnice, railway station 15:15 as 201 by Hamernice to Nebeská Rybná, 11 minutes, straight on as 205 (15:27) to Rychnov, railway station, 28 minutes; Rychnov, railway '
     'station 17:15 as 205 by Jaroslav to Zdobnice, 49 minutes; then empty to Rokytnice, 25 minutes.',
     ex(RO, NK, ['15:15'], '15:15@Rokytnice', L='201'), run_on('205', NK, RZ, '15:27', '15:27'), ex(RZ, ZH, ['17:15'], notvia=['Jahodov, křižovatka']), empty(ZH, RO, 25)))

CUR = '206'; KA = 'Zdobnice, Kačerov, odbočka Prorubky'
line(CUR, [RZ, 'Liberk, obecní úřad', KA],
 'A loop from Rychnov every two hours: out by Javornice and Liberk, obecní úřad to Kačerov, back at once by Kunčina Ves, Rampuše and Liberk, Hláska. The 19:16 through Jaroslav to Kunčina Ves and the 20:27 back are on card 220.',
 sim('206', 120, 'Every 120, 1 bus: Rychnov, railway station :08 in odd hours – Liberk – Kačerov – Kunčina Ves – Liberk – Rychnov, 61 minutes round. Kačerov is on the way and gets no time.',
     leg(RZ, RZ, '17:08', road(('17:08', RZ, KA), ('17:38', KA, RZ), wait=1), core_to=KA)))

CUR = '207'; LB = 'Libel, obecní úřad'
LT = 'Rychnov nad Kněžnou, Litohrady'; t_ = trip('12:24', '665283'); i_ = max(i for i, x in enumerate(t_['S']) if x == RN); P283 = (t_['S'][i_:], t_['times'][-1] - t_['times'][i_])   # its last part, hospital – Litohrady
L207 = road(('14:10', RZ, LB), ('14:53', LB, RS), wait=1)
O207, B207 = road(('15:02', RZ, CA), ('13:24', CA, KO)), seg('14:12', KO, RZ)
line(CUR, [RZ, 'Černíkovice, zámek', 'Lično, náves', LB, CA],
 'Rychnov – Černíkovice – Lično – Libel on the real minutes: one bus on to Častolovice and Kostelec, one on the loop to Libel and straight back. All buses from Kostelec go by Velká and Malá Lipovka, as the real 14:12. Really the 13:24 starts at Lično, and only it and the 14:12 back run to and from Kostelec; '
 'the other buses turn at Častolovice.',
 sim('207', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, railway station 13:02 (Lično 13:24), 15:07 and 17:10 to Kostelec, ' + str(O207[1]) + ' minutes; Kostelec 14:12, 16:15 (Častolovice 16:25) and 18:00 back, ' + str(B207[1]) + ' minutes. The 18:00 has no real bus; the real 15:02 and 17:07 leave 5 and 3 minutes earlier.',
     leg(RZ, KO, ['13:02', '15:07', '17:10'], O207, core_to=CA), leg(KO, RZ, ['14:12', '16:15', '18:00'], B207, knot=CA, knot_rt=10, core_to='Lično, náves')),
 sim('207 Libel + 665283', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, railway station 14:10 and 19:05 round by Černíkovice, Lično and Libel to Rychnov, centre, 52 minutes each; Rychnov, hospital 12:55 as 665283 to Litohrady, 12 minutes; Litohrady 13:08 back to the hospital, 8 minutes. '
     'Really the 12:55 comes from the loop 12:24 of 665283.',
     leg(RZ, RS, '14:10', L207, core_to=LB, notvia=[CA]), leg(RZ, RS, '19:05', L207, core_to=LB, notvia=[CA]),
     leg(RN, LT, '12:55', P283, L='665283', knot='Lipovka, bytovky', knot_rt=9), leg(LT, RN, '13:08', '13:08', L='665283', lay=1)))

CUR = '208'
line(CUR, [RN, VN, 'Doudleby nad Orlicí, u váhy', KO],
 'Rychnov – Vamberk – Doudleby – Kostelec, every two hours; line 200 (Pardubicko) runs on the same road in the hours between. The 14:02 from Kostelec is on card 220.',
 sim('208', 120, 'Every 120, 1 bus: Rychnov, hospital :02 in odd hours to Kostelec, 26 minutes; Kostelec :30 in even hours back, 25 minutes.',
     leg(RN, KO, '15:02', '15:02'), leg(KO, RN, '16:30', '14:32')))

CUR = '219'; KZ = 'Kvasiny, zámek'
R261 = join(('16:25', RZ, SN, '261'), ('15:36', SN, OP, '261')); K261 = seg('16:25', RZ, SN, '261')[1]
line(CUR, [RZ, 'Lukavice, škola', KZ],
 'Shift bus Rychnov – Lukavice – Kvasiny, zámek; the bus then runs the round Solnice 15:36 – Opočno – Rychnov of 261. The trips that turn at Lukavice, horní (16:27, back 16:50) are slots of the town line 665282.',
 sim('219 + 261', 480, 'Every 480 on the real minutes, 1 bus: Rychnov 13:00 to Kvasiny, zámek, 30 minutes; Kvasiny 14:21 back, 26 minutes; Rychnov, railway station ' + hm(936 - K261) + ' as 261 by Solnice (15:36) to Opočno, ' + str(R261[1]) + ' minutes; Opočno 16:01 by '
     'Záhornice and Zádolí to Rychnov, railway station, 39 minutes. Really the 15:36 starts at Solnice. Everyone gets off at Rychnov; apart the two rounds need 2 buses.',
     ex(RZ, KZ, ['13:00']), ex(KZ, RZ, ['14:21']), leg(RZ, OP, hm(936 - K261), R261, L='261', free=True, knot=SN, knot_rt=K261), ex(OP, RZ, ['16:01'], L='261')))

CUR = '220'; SY, PA, LQ, KV = 'Synkov-Slemeno, Synkov, kříž', 'Hřibiny-Ledská, Paseky', 'Lhoty u Potštejna, náves', 'Zdobnice, Kunčina Ves, bytovky'
R220 = road(('13:27', RN, SY), ('6:42', SY, KO)); B220 = road(('15:00', KO, RZ), ('4:55', RZ, RN))
K206 = seg('13:00', RN, RZ, '206')[1]; O206, B206 = join(('13:00', RN, RZ, '206'), ('19:16', RZ, KV, '206')), join(('20:27', KV, RZ, '206'), ('4:55', RZ, RN, '220'))
line(CUR, [RN, SY, CA, KO],
 'Rychnov – Synkov – Častolovice – Kostelec, two trips to Kostelec (13:27 and 14:25) and back at 15:00, on the real minutes. The 13:27 goes by Častolovice, škola and Hřibiny-Ledská, Paseky, on the road of the morning bus: it also '
 'stands for the school round Častolovice 13:30 – Paseky – 13:44. The two buses also run trips of 222, 208 and 206; everyone gets off where the number changes.',
 sim('220 + 222', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, hospital 14:25 by Častolovice, railway station to Kostelec, 34 minutes; Kostelec 15:00 back, 38 minutes; then empty to Kostelec, 26 minutes; Kostelec 17:42 as 222 to Lhoty u '
     'Potštejna, 22 minutes; Lhoty 18:06 back to Kostelec, 19 minutes; then empty to Rychnov, 26 minutes. The 18:06 has no real bus, and really the 15:00 ends at the railway station.',
     ex(RN, KO, ['14:25']), leg(KO, RN, '15:00', B220, core_to=RZ, lay=1), empty(RN, KO, 26), ex(KO, LQ, ['17:42'], L='222'), leg(LQ, KO, '18:06', '4:20', L='222'), empty(KO, RN, 26)),
 sim('220 Paseky + 208 + 206', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, hospital 13:26 (really 13:27) by Synkov and Paseky to Kostelec, ' + str(R220[1]) + ' minutes; Kostelec 14:02 as 208 by Vamberk back to the hospital, 25 minutes; hospital ' + hm(1156 - K206) + ' as 206 by the railway station (19:16) and '
     'Jaroslav to Kunčina Ves, ' + str(O206[1]) + ' minutes; Kunčina Ves 20:27 back, ' + str(B206[1]) + ' minutes. Really the last two start and end at the railway station.',
     leg(RN, KO, '13:26', R220), ex(KO, RN, ['14:02'], L='208'), leg(RN, KV, hm(1156 - K206), O206, L='206', free=True, knot=RZ, knot_rt=K206), leg(KV, RN, '20:27', B206, L='206', free=True, core_to=RZ)))

CUR = '225'
line(CUR, [CA, KO, RZ, 'Skuhrov nad Bělou, Klečkov', DZ],
 'Častolovice – Kostelec – Tutleky – Rychnov – Skuhrov – Uhřínov – Deštné, every two hours. In the hours between, the buses Častolovice – Rychnov are on card 204, so Častolovice – Rychnov runs once an hour. '
 'The shift bus from Častolovice to Škoda Auto is a line of its own, and so are the real buses Rychnov – Deštné between the two-hour ones.',
 sim('225', 120, 'Every 120, 2 buses: Častolovice :48 in even hours – Kostelec – Rychnov – Skuhrov – Uhřínov – Deštné, 95 minutes; Deštné :54 in even hours back (not by Uhřínov village), 79 '
     'minutes.', leg(CA, DZ, '14:48', '14:48', knot=RZ, core_to='Skuhrov nad Bělou, Klečkov'), leg(DZ, CA, '14:54', '14:54', core_to=RZ)),
 sim('225 Škoda', 480, 'Every 480 on the real minutes, 1 bus: Častolovice 12:45 to Kvasiny, Škoda Auto, 45 minutes; Škoda Auto 14:25 back, 48 minutes.',
     ex(CA, KS, ['12:45']), ex(KS, CA, ['14:25'])),
 sim('225 Deštné', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, railway station 14:18 and 18:50 to Deštné, ' + str(seg('18:48', RZ, DZ)[1]) + ' minutes; Deštné 11:52 and 17:54 back, ' + str(seg('17:54', DZ, RZ)[1]) + ' minutes. The 18:50 brings the bus for the 11:52.',
     leg(RZ, DZ, ['14:18', '18:50'], '18:48', core_to='Deštné v Orlických horách, Národní dům', notvia=['Liberk, Uhřínov, Statek']), ex(DZ, RZ, ['11:52', '17:54'], '17:54')))

CUR = '260'; DR, DA = 'Dobré, Rovné, klubovna', 'Dobré, autobusová stanice'
line(CUR, [RZ, SK, DA, DB],
 'Rychnov – Solnice – Kvasiny – Skuhrov – Dobré – Dobruška every two hours, and one bus between Dobruška, Dobré and Rovné, in turn to Rovné and by the hamlets of Podbřezí to Dobré. The 14:04 from Skuhrov by Brocná to Solnice is on card 204.',
 sim('260', 120, 'Every 120, 2 buses: Rychnov :15 in even hours to Dobruška, 63 minutes; Dobruška :40 in even hours back, 65 minutes.',
     leg(RZ, DB, '14:15', '14:15'), leg(DB, RZ, '16:40', '12:35')),
 sim('260 Rovné', 480, 'Every 480 on the real minutes, 1 bus: Dobruška 13:30, 15:45 and 17:45 to Rovné, 23 minutes; Rovné 14:03, 16:10 and 18:10 back, 23 minutes; Dobruška 14:50, 16:35 and 19:45 by Podbřezí to Dobré, 20 minutes; '
     'Dobré 15:12, 16:57 and 20:10 by Podbřezí back, 23 minutes. The real 17:45 ends at Dobré and the real bus out by Podbřezí is the 15:12; the 16:35, the 16:57 and the 18:10 have no real bus.',
     leg(DB, DR, ['13:30', '15:45', '17:45'], '15:45', core_to=DA, notvia=[RZ, 'Podbřezí, Lhota']), leg(DR, DB, ['14:03', '16:10', '18:10'], '16:10'),
     leg(DB, DA, ['14:50', '16:35', '19:45'], '15:12@Dobruška', via=['Podbřezí, Lhota']), leg(DA, DB, ['15:12', '16:57', '20:10'], '15:12@Dobré', via=['Podbřezí, Lhota'], notvia=[RZ])))

CUR = '261'; TV, VO = 'Trnov, náves', 'Voděrady, náves'
V1, V2 = road(('13:55@Voděrady', VO, KS), ('13:01', KS, RZ)), road(('19:06', OP, VO), ('13:55@Voděrady', VO, KS))
line(CUR, [RZ, SN, 'Byzhradec', TV, OP],
 'Rychnov – Kvasiny, Škoda Auto – Solnice – Byzhradec – Voděrady – Opočno, every two hours. Every bus goes past Škoda Auto, and out also by Voděrady, as the shift buses do (Škoda Auto 13:29 '
 'and 14:21); the other real trips go straight. The two shift links that meet at Trnov at 13:53 are lines of their own, '
 'and one of them also takes the last round, 18:25 from Rychnov and 19:06 from Opočno. '
 'The round Solnice 15:36 – Opočno – 16:01 – Rychnov by Zádolí and Záhornice is on card 219.',
 sim('261', 120, 'Every 120, 1 bus: Rychnov :10 in even hours to Opočno, 49 minutes; Opočno :01 in odd hours back, 40 minutes.',
     leg(RZ, OP, '14:10', '14:10', knot=SN), leg(OP, RZ, '15:01', '13:01')),
 sim('261 Voděrady', 480, 'Every 480 on the real minutes, 1 bus: Kvasiny, Škoda Auto 13:34 by Solnice and Trnov to Voděrady, 19 minutes; Voděrady 13:55 by Škoda Auto to Rychnov, ' + str(V1[1]) + ' minutes; Rychnov, railway station 18:25 straight to Opočno, 33 minutes; '
     'Opočno 19:06 by Voděrady (19:22) to Škoda Auto, ' + str(V2[1]) + ' minutes. Really the 13:55 ends at Škoda Auto and the 19:06 at Voděrady.',
     ex(KS, VO, ['13:34@Kvasiny']), leg(VO, RZ, '13:55', V1, core_to=KS), ex(RZ, OP, ['18:25']), leg(OP, KS, '19:06', V2, core_to=VO)),
 sim('261 Trnov + 266', 480, 'Every 480 on the real minutes, 1 bus: Dobruška 13:34 by Opočno to Trnov, 19 minutes; Trnov 13:55 back by Zádolí and Záhornice, 22 minutes; Dobruška 15:10 as 266 by Dobřany and Nedvězí to Deštné, 55 minutes; '
     'then empty to Dobruška, 37 minutes. The real 266 runs once a day, at 7:10; the 15:10 has no real bus.',
     ex(DB, TV, ['13:34@Dobruška']), ex(TV, DB, ['13:55@Trnov']), leg(DB, DZ, '15:10', '7:10', L='266'), empty(DZ, DB, 37)))
CUR = '266'; line(CUR, [DB, 'Bohdašín', 'Dobřany', DZ], 'One trip a day, Dobruška 7:10 by Janov, Dobřany and Nedvězí to Deštné; no other bus serves Nedvězí. It is on card 261, line 261 Trnov + 266.')

CUR = '265'; VZ, VJ = 'Voděrady, zastávka', 'Voděrady, Ježkovice'
line(CUR, [RZ, 'Lično, náves', VO, OP, DB],
 'Rychnov – Lično – Voděrady – Přepychy – Opočno – Dobruška, once an hour. There are two roads at Voděrady: straight by the main-road stop, or round Ježkovice, Vyhnanice and Nová Ves. Each bus goes out '
 'one road and back the other, as the real ones do. Of the real buses only the 12:28 from Dobruška goes round by Černíkovice, zámek.',
 sim('265', 120, 'Every 120, 1 bus: Rychnov, railway station :43 in odd hours straight to Opočno and Dobruška, 47 minutes; Dobruška :32 in even hours back round Ježkovice and by Černíkovice, zámek, 65 minutes. The bus turns in 2 minutes at Dobruška.',
     leg(RZ, DB, '15:43', '15:43', core_to=VO, notvia=[VJ]), leg(DB, RZ, '14:32', '12:28', knot=OP, core_to='Lično, náves', via=[VJ])),
 sim('265 Ježkovice', 120, 'Every 120, 1 bus: Rychnov, railway station :31 in even hours round Ježkovice to Opočno and Dobruška, 66 minutes; Dobruška :39 in odd hours by Opočno (:46) straight back, 49 minutes. The bus turns in 2 minutes at Dobruška and in 3 at Rychnov.',
     leg(RZ, DB, '12:31', '12:24', core_to=OP, via=[VJ]), leg(DB, RZ, '13:39', road(('12:28', DB, OP), ('15:40', OP, RZ)), knot=OP, via=[VZ], knot_rt=7)))

CUR = '931'; CT, UB = 'Česká Třebová, Terminál Jana Pernera', 'Ústí nad Orlicí, autobusové nádraží'
line(CUR, [RN, VN, 'Potštejn, pila', UB, CT],
 'The Transdev buses of 931, Rychnov – Vamberk – Potštejn – Ústí nad Orlicí – Česká Třebová; the BusLine buses of the same number are on Orlickoústecko.',
 sim('931', 240, 'Every 240, 1 bus: Rychnov, hospital 12:22 and 16:22 by Doudleby and Záměl to Česká Třebová, 76 minutes; Česká Třebová 14:22 and 18:22 back, 81 minutes.',
     leg(RN, CT, '16:22', '16:22'), leg(CT, RN, '14:22', '14:22', core_to=RZ)),
 sim('931 Ústí', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, hospital 14:00 to Ústí nad Orlicí, bus station, 51 minutes; Ústí 15:27 back, 48 minutes.',
     ex(RN, UB, ['14:00'], notvia=[CT]), ex(UB, RN, ['15:27'], notvia=[CT])))

CUR = '115'; B115 = road(('14:20', HK, RZ), ('16:55', RZ, RN))
line(CUR, [RN, VN, KO, CA, TN, 'Třebechovice pod Orebem, Masarykovo náměstí', HK],
 'Rychnov – Kostelec – Častolovice – Týniště – Třebechovice – Hradec Králové on the real minutes and roads: the main line by Vamberk and Běleč, 115 Blešno by Tutleky, Nepasice and Blešno. '
 'The real 12:49 from Častolovice to Rychnov has no slot of its own; the 11:30 from Hradec Králové passes there half an hour earlier.',
 sim('115', 480, 'Every 480 on the real minutes, 2 buses: Rychnov, hospital 14:30 to Hradec Králové, 94 minutes; Hradec Králové 16:55 back by Tutleky, 81 minutes; Rychnov, hospital 17:50 to Hradec Králové, 94 minutes; Hradec Králové 11:30 back by '
     'Vamberk, 85 minutes. The 17:50 has no real bus; it brings the bus for the 11:30.',
     ex(RN, HK, ['14:30']), ex(HK, RN, ['16:55'], core_to=RZ), leg(RN, HK, '17:50', '14:30'), ex(HK, RN, ['11:30'], via=['Vamberk, náměstí'])),
 sim('115 Blešno', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, hospital 11:47 by Tutleky and Blešno to Hradec Králové, 90 minutes; Hradec Králové 14:20 by Blešno and straight from Kostelec back, ' + str(B115[1]) + ' minutes.',
     ex(RN, HK, ['11:47'], via=['Blešno, obecní úřad']), leg(HK, RN, '14:20', B115, core_to=RZ, via=['Blešno, obecní úřad'])))

# ------------------------------------------------------------------------------------------------ Kostelec nad Orlicí
CUR = '221'
line(CUR, [KO, CA, 'Olešnice, prodejna', 'Hřibiny-Ledská, Velká Ledská'],
 'A loop from Kostelec by Častolovice, Hřibiny, Ledská, Olešnice and Čestice back to Kostelec, four times on the real minutes. Really the second one starts and ends at Častolovice (14:22); here the bus comes from Kostelec.',
 sim('221', 480, 'Every 480 on the real minutes, 1 bus: Kostelec 13:15, 14:15, 15:37 and 17:15, 42 minutes round. The 14:15 is at Častolovice, railway station at 14:22.',
     leg(KO, KO, ['13:15', '14:15', '15:37', '17:15'], '13:15', core_to='Olešnice, prodejna')))

CUR = '222'; CH = 'Choceň, železniční stanice'
line(CUR, [KO, BP, 'Koldín', CH],
 'Kostelec – Kostelecká Lhota – Borovnice – Koldín – Choceň, once an hour. Really the 17:42 and the 18:42 from Kostelec end at Lhoty u Potštejna: the 17:42 there is on card 220, line 220 + 222, and 227 comes at 18:50.',
 sim('222', 60, 'Every 60, 2 buses: Kostelec :42 to Choceň, 47 minutes; Choceň :33 back, 45 minutes.', leg(KO, CH, '13:42', '13:42', core_to=BP), leg(CH, KO, '13:33', '13:33')))

CUR = '227'; LP = 'Lhoty u Potštejna, náves'
line(CUR, [KO, 'Doudleby nad Orlicí, železniční stanice', 'Vrbice, obecní úřad', BP, LP],
 'Kostelec – Doudleby – Vrbice – Krchleby – Borovnice – Lhoty u Potštejna, on the real minutes. The 18:17 really ends at Borovnice.',
 sim('227', 480, 'Every 480 on the real minutes, 1 bus: Kostelec 12:02, 14:00, 15:23 and 18:17 to Lhoty u Potštejna, 33 minutes; Lhoty 12:40, 14:40, 15:58 and 18:52 back, 31 minutes. The 18:52 has no real bus.',
     ex(KO, LP, ['12:02', '14:00', '15:23', '18:17'], '12:02', core_to=BP), leg(LP, KO, ['12:40', '14:40', '15:58', '18:52'], '14:40')))

CUR = '223'; VC, BS = 'Čermná nad Orlicí, Velká Čermná, obecní úřad', 'Borohrádek, škola'
line(CUR, [KO, 'Zdelov, obecní úřad', 'Borohrádek, autobusová stanice', BS, VC],
 'Kostelec – Zdelov – Borohrádek – Malá and Velká Čermná. Really two rounds a day, both in the morning: Kostelec 5:15 and 7:22, back 5:47 and 7:48; the second turns at Borohrádek, school. In the afternoon the third round takes the '
 'passengers of 211 on from Borohrádek to Čermná.',
 sim('223', 480, 'Every 480, 1 bus: Kostelec 13:15, 15:22 and 17:46 by Zdelov and Borohrádek to Velká Čermná, 28 minutes; Velká Čermná 13:47, 15:52 and 18:16 back, 33 minutes. The first two rounds are the real morning ones eight hours later; '
     'the third leaves Borohrádek at 18:04, just after the 211 that really runs on to Čermná.',
     leg(KO, VC, ['13:15', '15:22', '17:46'], '5:15', core_to=BS), leg(VC, KO, ['13:47', '15:52', '18:16'], '5:47', knot=BS)))

# ------------------------------------------------------------------------------------------------ Týniště nad Orlicí
CUR = '210'
# the 9:51 of 275 from náměstí, with the way from the railway station and back to it (210 out at 15:00, 211 in at 14:03)
R275 = [seg('15:00', TZ, TN), seg('9:51', TN, TN, '665275'), seg('14:03', TN, TZ, '211')]; R275 = (R275[0][0] + R275[1][0][1:] + R275[2][0][1:], sum(x[1] for x in R275))
line(CUR, [TZ, KH, 'Lično, náves', 'Černíkovice, zámek', SN],
 'One bus from Týniště every two hours: a loop by Lípa and Rašovice, then to Lično and Solnice and back. The shift bus to Škoda Auto is a line of its own and also runs 275 round Štěpánovsko. To Rychnov '
 'the line runs only in the morning and in the evening.',
 sim('210', 120, 'Every 120, 1 bus: Týniště, railway station :35 in even hours round Lípa and Rašovice, 23 minutes; :00 in odd hours by Křivice and Lično to Solnice, 38 minutes; Solnice :49 in odd hours '
     'back, 32 minutes.',
     leg(TZ, TZ, '14:35', '14:35', core_to='Lípa nad Orlicí, škola'), leg(TZ, SN, '15:00', '15:00', core_to='Lično, náves', notvia=[KS]), leg(SN, TZ, '15:49', '15:49', core_to='Lično, náves', notvia=[KS])),
 sim('210 Škoda + 275', 480, 'Every 480 on the real minutes, 1 bus: Týniště, railway station 12:51 to Kvasiny, Škoda Auto, 39 minutes; Škoda Auto 14:25 back by Voděrady, 51 minutes; Týniště, railway station 17:49 by náměstí (17:51) as 275 round Štěpánovsko '
     'and Nová Ves, ' + str(R275[1]) + ' minutes. The real 275 leaves náměstí at 9:51; the 17:51 has no real bus.',
     ex(TZ, KS, ['12:51']), ex(KS, TZ, ['14:25']), leg(TZ, TZ, hm(17 * 60 + 51 - seg('15:00', TZ, TN)[1]), R275, L='665275', free=True)))
CUR = '665275'; line(CUR, [TN, 'Štěpánovsko'], 'Two trips in the morning, 7:00 and 9:51 from náměstí; no other bus serves Štěpánovsko. The 9:51 is on card 210, line 210 Škoda + 275.')

CUR = '211'; BA = 'Borohrádek, autobusová stanice'
line(CUR, [TZ, 'Albrechtice nad Orlicí, obchodní centrum', 'Nová Ves, obecní úřad', BA],
 'Týniště – Albrechtice – Nová Ves – Žďár – Borohrádek, every two hours. Really the 17:37 runs on to Velká Čermná; in the game 223 takes its passengers on from '
 'Borohrádek at 18:04.',
 sim('211', 120, 'Every 120, 1 bus: Týniště, railway station :37 in odd hours to Borohrádek, bus station, 23 minutes; Borohrádek :03 in even hours back, 20 minutes.',
     leg(TZ, BA, '13:37', '13:37'), leg(BA, TZ, '14:03', '14:03')))

CUR = '270'
line(CUR, [DB, OP, 'Bolehošť, škola', KH],
 'Dobruška – Pohoří – Opočno – Přepychy – Bolehošť – Křivice, two trips each way. The 12:18 goes by Očelice, the other by Přepychy. Really only the 12:18 runs from Dobruška; the 14:38 and both trips back '
 'start and end at Opočno.',
 sim('270', 480, 'Every 480 on the real minutes, 1 bus: Dobruška 12:18 by Pohoří, Opočno (12:37) and Očelice to Křivice, 40 minutes; Křivice 13:04 back by Přepychy and Opočno, 36 minutes; Dobruška 14:19 by Pohoří, Opočno (14:38) and Přepychy to Křivice, 40 minutes; Křivice 15:14 back, 36 minutes.',
     ex(DB, KH, ['12:18']), leg(KH, DB, '13:04', '6:54', core_to=OP),
     leg(DB, KH, '14:19', road(('12:18', DB, OP), ('14:38', OP, KH)), knot=OP, knot_rt=19, core_to='Bolehošť, škola'), leg(KH, DB, '15:14', '6:54', core_to=OP)))

# ------------------------------------------------------------------------------------------------ mountains
CUR = '240'; BO, RC, OZ = 'Bartošovice v Orlických horách, obecní úřad', 'Říčky v Orlických horách, obecní úřad', 'Orlické Záhoří, kostel'
line(CUR, [RO, BO, OZ, DN],
 'Rokytnice – Bartošovice – Orlické Záhoří – Šerlich – Deštné on the real minutes, and one bus that runs from Rokytnice in turn to Říčky and to Bartošovice. The real 19:05 goes on from Říčky to Bartošovice (19:36), where the bus stays; here the same bus goes there by Rokytnice (19:53).',
 sim('240', 480, 'Every 480 on the real minutes, 2 buses: Rokytnice 15:15, 17:05 and 19:05 to Deštné, 72 minutes; Deštné, Národní dům 12:45, 15:45 and 17:38 back, 70 minutes. The real 17:05 ends at Orlické Záhoří; the 19:05 and the 17:38 are the real 11:05 and 9:38.',
     leg(RO, DN, ['15:15', '17:05', '19:05'], '15:15@Rokytnice', core_to=OZ), leg(DN, RO, ['12:45', '15:45', '17:38'], '12:45')),
 sim('240 Říčky', 480, 'Every 480, 1 bus: Rokytnice 12:15, 14:25, 17:10 and 19:05 to Říčky, 14 minutes, and at once back (12:31, 14:40, 17:25, 19:20), 15 minutes; Rokytnice 13:05, 15:20, 18:25 and 19:37 to Bartošovice, 16 minutes, '
     'and back 13:23, 15:38, 18:43 and 19:55, 17 minutes. The three later rounds to Říčky, the 13:05 and the 15:38 are real, the 19:37 stands for the end of the 19:05, and the others bring the bus to its next trip.',
     leg(RO, RC, ['12:15', '14:25', '17:10', '19:05'], '14:25'), leg(RC, RO, ['12:31', '14:40', '17:25', '19:20'], '14:40', lay=1), leg(RO, BO, ['13:05', '15:20', '18:25', '19:37'], '13:05', notvia=[RC, OZ]), leg(BO, RO, ['13:23', '15:38', '18:43', '19:55'], '15:38', notvia=[OZ])))

CUR = '981'; DZS = 'Doudleby nad Orlicí, železniční stanice'
line(CUR, [DZS, VN, 'Rybná nad Zdobnicí, kostel', ZA],
 'Doudleby – Vamberk – Rybná nad Zdobnicí – Žamberk, every two hours, and in between a round Žamberk – Slatina – Vamberk and back by Pekelec with the same bus. Really the round runs once, at 13:27 and 14:05.',
 sim('981', 120, 'Every 120, 1 bus: Doudleby, railway station :00 in odd hours to Žamberk, 25 minutes; Žamberk :27 by Slatina to Vamberk, 36 minutes; Vamberk :05 in even hours by Pekelec to Žamberk, 28 minutes; Žamberk :35 to Doudleby, '
     '24 minutes. The bus turns in 1 or 2 minutes, as the real one does from 13:00 to 15:00.',
     leg(DZS, ZA, '13:00', '13:00', lay=1), leg(ZA, VN, '13:27', '13:27', via=['Slatina nad Zdobnicí, škola'], notvia=[DZS]), leg(VN, ZA, '14:05', '14:05', notvia=[DZS]), leg(ZA, DZS, '14:35', '14:35')))

# ------------------------------------------------------------------------------------------------ town lines
CUR = '665281'; a_, b_ = seg('11:45', RN, RN, '665285'), seg('12:22', RN, RZ); R285 = (a_[0] + b_[0][1:], a_[1] + b_[1])   # the loop of 665285, then on to the railway station
MT, DZV = 'Vamberk, Merklovice, točna', 'Vamberk, dolní závod'
line(CUR, [RZ, 'Rychnov nad Kněžnou, Roveň, most', VN, MT],
 'Rychnov – Dlouhá Ves – Roveň – Peklo – Vamberk – Merklovice, once an hour. One bus, which turns at once at both ends, as the real one does from 14:56 to 18:27. '
 'The round by the works at Vamberk, dolní závod is a line of its own; its bus also runs the 11:45 of 665285 round Jahodov. The 16:55 from Merklovice really ends at Vamberk, sokolovna.',
 sim('MHD Rychnov 665281', 60, 'Every 60, 1 bus: Rychnov, railway station :27 to Merklovice, 28 minutes; Merklovice :56 back, 31 minutes.',
     leg(RZ, MT, '15:27', '15:27', lay=0, notvia=[DZV]), leg(MT, RZ, '15:56', '15:56', core_to='Vamberk, sokolovna', lay=1, notvia=[DZV])),
 sim('MHD Rychnov dolní závod + 665285', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, railway station 13:17 by the works at Vamberk, dolní závod (13:39) to Merklovice, 30 minutes; Merklovice 14:05 by dolní závod (14:16) back to the hospital, 37 minutes; '
     'hospital 11:45 as 665285 round Dlouhá Ves, Roveň and Jahodov (12:05) to the hospital (12:18) and the railway station, 38 minutes. Apart the two need 2 buses.',
     ex(RZ, MT, ['13:17'], via=[DZV]), ex(MT, RN, ['14:05'], road(('14:05', MT, RZ), ('7:57', RZ, RN)), core_to=RZ, via=[DZV]),
     leg(RN, RZ, '11:45', R285, L='665285', free=True, core_to='Jahodov, křižovatka')))
CUR = '665285'; line(CUR, [RN, 'Jahodov, křižovatka'], 'One trip a day, 11:45 from the hospital round Dlouhá Ves, Roveň and Jahodov; no other bus runs from Jahodov to Rychnov in the afternoon. It is on card 665281, line MHD Rychnov dolní závod + 665285.')

CUR = '665282'; LH = 'Lukavice, horní'
line(CUR, [RZ, 'Rychnov nad Kněžnou, sídliště Nad Habrovou', LH],
 'Rychnov – Nad Habrovou – Panská Habrová – Lukavice, once an hour. The 16:27 and the 16:50 back are numbered 219. Really the 13:28 turns at Nad Habrovou and the 18:40 at the turn-off to Prorubky.',
 sim('MHD Rychnov 665282', 60, 'Every 60, 1 bus: Rychnov, railway station :28 to Lukavice, horní, 18 minutes; Lukavice :55 back, 21 minutes.',
     leg(RZ, LH, '15:28', '15:28', lines=['665282', '219'], core_to='Rychnov nad Kněžnou, sídliště Nad Habrovou', notvia=[]), leg(LH, RZ, '15:55', '15:55', lines=['665282', '219'], knot='Rychnov nad Kněžnou, sídliště Nad Habrovou')))

CUR = '665283'
line(CUR, [RN, 'Rychnov nad Kněžnou, Lidické náměstí', RZ],
 'A loop round Rychnov from the hospital, four times on the real minutes. The first one really goes on to Litohrady and back: that part (12:55 and 13:08) is on card 207.',
 sim('MHD Rychnov 665283', 480, 'Every 480 on the real minutes, 1 bus: hospital 12:24, 14:05, 14:50 and 15:35 – Staré náměstí – Draha – Lidické náměstí – Penny market – railway station – hospital, 30 minutes.',
     leg(RN, RN, ['12:24', '14:05', '14:50', '15:35'], '14:05', core_to=RZ)))

CUR = '665021'; KD, PO = 'Kostelec nad Orlicí, Kozodry', 'Kostelec nad Orlicí, Povidlov'
line(CUR, [KO, KD],
 'The town bus of Kostelec, timetable from 1 January 2027, on the real minutes: náměstí – Na Skále – Kostelecká Lhota – Kozodry and back, then a loop round the town. Every bus back makes the loop, also by Technické služby; really '
 'the loops are at 13:06 and 14:36.',
 sim('MHD Kostelec nad Orlicí', 480, 'Every 480 on the real minutes, 1 bus: náměstí 12:27, 13:28 and 15:00 to Kozodry, 15 minutes; Kozodry 12:44, 13:50 and 15:17 by náměstí and round the town to náměstí, 43 minutes. The 15:17 has no real bus.',
     leg(KO, KD, ['12:27', '13:28', '15:00'], '12:27', lay=1), leg(KD, KO, ['12:44', '13:50', '15:17'], road(('12:45', KD, PO), ('14:36', PO, KO)))))

CUR = '665271'; PV, RA = 'Týniště nad Orlicí, Petrovičky, autoservis', 'Týniště nad Orlicí, Rašovice, škola'
line(CUR, [TN, KH, RA],
 'The town lines 271 and 273 of Týniště, run in turn by one bus on the real minutes: as 273 to Petrovičky, then as 271 by Křivice to Rašovice. Everyone gets off at náměstí in between. Really the 15:40 turns at Křivice. A second bus runs 271 at 14:05 round '
 'Lípa and at 14:42 to Posádková správa.',
 sim('MHD Týniště 271 + 273', 480, 'Every 480 on the real minutes, 1 bus: náměstí 13:00, 14:20 and 15:15 as 273 to Petrovičky, 12 minutes, back 13:13, 14:33 and 15:28, 9 minutes; náměstí 13:35, 14:44 and 15:40 as 271 by Křivice to Rašovice, 17 '
     'minutes, back 13:53, 15:02 and 15:58, 12 minutes. The 14:44 and the 15:02 have no real bus. Apart the two lines need 2 buses.',
     ex(TN, PV, ['13:00', '14:20', '15:15'], L='665273', lay=1), ex(PV, TN, ['13:13', '14:33', '15:28'], L='665273', lay=1),
     leg(TN, RA, ['13:35', '14:44', '15:40'], '13:35', core_to='Týniště nad Orlicí, Křivice, hřiště'), leg(RA, TN, ['13:53', '15:02', '15:58'], '13:53', lay=1)),
 sim('MHD Týniště 271', 480, 'Every 480 on the real minutes, 1 bus: náměstí 14:05 round Lípa, 15 minutes; náměstí 14:42 to Posádková správa, 11 minutes; Posádková správa 15:06 back, 9 minutes. Really the last two run Monday to Thursday.',
     ex(TN, TN, ['14:05'], via=['Lípa nad Orlicí, u Bartošů']), ex(TN, 'Posádková správa', ['14:42']), ex('Posádková správa', TN, ['15:06'])))
CUR = '665273'; line(CUR, [TN, PV], 'On the card of MHD Týniště 271: one bus runs both lines in turn.')

c['lines'] = LINES; c['cross_trips'] = CROSS
c['unmodelled'] = {
 '209': 'Two trips a day, Rokytnice 6:51 to Vamberk and Vamberk 22:55 back. Its stops are on 201, 202 and 981 here and on 982 (Orlickoústecko).',
 '217': 'One trip a day, Rychnov 22:37 by Dlouhá Ves and Peklo to Vamberk, which runs on as 209. All its stops are on MHD Rychnov 665281.',
}
c['coverage_exceptions'] = {}
# ---- one entry per line whose typed departures differ from the real ones: what is typed, what has no slot, what has no real bus; the other way
c['owner_checks'] = [
 ['202', 'Typed every 90, five or six times each way as really, but off the real minutes: eight of the ten real trips are 15 to 41 minutes from a slot.',
  'every 60 on the real minutes (Rychnov :42, Žamberk :35), eight times each way, 2 buses instead of 1.'],
 ['210', 'Typed every 120. The 12:53 from Rychnov to Lično and the 13:06 from Křivice, the end of the loop 12:40, have no slot; the 17:15 to Lično is 15 minutes from the slot to Solnice.', 'the loop and the run to Solnice as two lines every 120, 2 buses instead of 1.'],
 ['211', 'The 17:37 ends in the game at Borohrádek; its passengers to Čermná change to 223 (18:04).', '211 every 120 on to Velká Čermná, all its minutes moved by about 10, also 1 bus.'],
 ['222', 'The 14:07 from Kostelec to Kozodry has no slot; the town bus of Kostelec runs there at 13:28 and 15:00.', 'a line for it, every 480, back empty, 1 bus more.'],
 ['225', 'The 13:52 from Deštné is an hour from a slot (12:54, 14:54). The 13:48 from Častolovice, which really goes on to Deštné, is two buses in the game: 13:48 to Rychnov, 14:18 to Deštné.', 'a second bus on 225 Deštné for the 13:52.'],
 ['260', 'The 15:12 from Dobruška by Podbřezí to Rychnov is split: Podbřezí has its bus at 14:50, Rychnov at 14:40.', 'a line for the 15:12 as it runs, every 480, back empty, 1 bus more.'],
 ['261', 'Every bus of the two-hour line runs past Škoda Auto, so the real 16:25 from Rychnov, which goes straight, is 15 minutes from a slot.', 'the two-hour line on the straight road and the shift trips 13:01 and 14:10 on a line of their own, 1 bus more.'],
 ['263', 'Three short trips have no slot: Dobruška 13:20 and 14:00 to Opočno and 13:35 back; 111, 313 and 264 run on that road.', 'a line for them, every 480, 1 bus more.'],
 ['309', 'Typed every 40, twelve times each way between 12:00 and 20:00, with the shift bus and the buses by Provodov 15; really 13. Nine of the 21 real trips on the main road are 12 to 20 minutes from a slot.',
  'every 30 near the real minutes (Rychnov :03 and :33, Náchod :10 and :40), 16 each way, 6 buses instead of 4 on that line.'],
 ['210 Škoda + 275', 'Of the two morning rounds of 275 only the 9:51 is typed; the 7:00 has no slot.', 'a line for both, every 480, 1 bus more.']]
if JOIN_313_330: c['owner_checks'].append(['313', 'Typed every 120 together with 330. At Jaroměř the real buses run through at 14:30 to Nové Město and at 15:25 and 19:25 to Dobruška. The 16:20 from Jaroměř really ends at Jasenná; in the game it goes on to České Meziříčí, and the 16:52 back has no real bus. The 13:45 from '
  'Jaroměř, Na Obci by Šestajovice to Jasenná has no slot; 316 has a bus on that road at 14:15 (Náchodsko).',
  '313 and 330 as two lines every 120, 2 buses each, 4 instead of 3.'])
c['network_state'] = [
 ['in', 'Regular timetables of 13 December 2026', 'Every line runs its regular timetable on Tuesday 12 January 2027. The bridge between Týniště and Albrechtice is open again, so 211 runs its regular road.'],
 ['in', '264 and 331, winter timetables to 6 March 2027', 'The winter timetables are modelled; other ones run from 7 March 2027.'],
 ['in', 'MHD Kostelec nad Orlicí, timetable from 1 January 2027', 'The new timetable is modelled: 15 trips on a workday, one bus.'],
 ['out', 'Weekend and seasonal lines 250, 291, 294, 295, 297, 393, 395, 396 and 397, the ski buses and the coach 690 Pardubice – Deštné', 'No trips on Tuesday 12 January 2027.'],
 ['out', 'Stops with a bus only early in the morning', 'Left off, as other stops of the same place have their buses: Rychnov, Strojnická; Týniště, Elitex; Zdelov, Moravsko and koupaliště; six stops in Nové Město on the 8:27 town trip of 267; Choceň, evangelický kostel, '
  'Dvořisko and Vysokomýtská. The two morning trips of 222 to and from Vysoké Mýto are left off too; 940 (Orlickoústecko) runs there.'],
 ['out', 'Lines of other pages in these towns', 'In the okres: 110 is on Hradecko · Jičínsko; 305, 308, 316, 332, 333 and 337 on Náchodsko; 200 and 612 on Pardubicko; 243, 902, 931 of BusLine, 943, 982 and 991 on Orlickoústecko; the coach 853 on Prostějovsko. '
  'Outside it, where lines of this page end: at Nové Město nad Metují also 330, 333 + 307, 334 and 336 (Náchodsko); at Jaroměř 107 + 315, 112 and 311 (Hradecko · Jičínsko), 306, 312, 314, 316 and 330 (Náchodsko), 407 + 451 and 410 (Trutnovsko); '
  'at Česká Skalice 302, 306, 320, 333 + 307, 411 and 421 (Náchodsko); at Žamberk 243, 902, 950 + 980, 963 + 960, 970 and 982 (Orlickoústecko) and 853 (Prostějovsko); at Choceň 903, 926, 940 and 943 (Orlickoústecko), 615 (Pardubicko) and 818 (Svitavsko). '
  'Hradec Králové, Náchod, Ústí nad Orlicí and Česká Třebová have many more lines, which are not listed here.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

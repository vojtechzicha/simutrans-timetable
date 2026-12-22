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
 sim('263 Pohoří', 480, 'Every 480, 1 bus: Dobruška 15:10 by Opočno and Pohoří to České Meziříčí, 22 minutes; České Meziříčí 15:34 by Pohoří and Pulice back, 21 minutes, on the road of the real morning bus. The 15:34 has no real bus.',
     ex(DB, CM, ['15:10'], via=['Pohoří, kovárna']), leg(CM, DB, '15:34', '6:32', via=['Pohoří, kovárna'])))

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

CUR = '204'; OL = 'Osečnice, Lomy'; SK = 'Skuhrov nad Bělou, nákupní středisko'
line(CUR, [RZ, SN, SK, OL],
 'Osečnice – Skuhrov – Kvasiny – Solnice – Rychnov and on as 225 by Kostelec to Častolovice, every two hours; passengers stay on at Rychnov, centre, where the number changes, as on the real 16:05 from '
 'Osečnice. The round Solnice 14:32 – Osečnice – 14:57 back is on card 261, line 204 + 261.',
 sim('204 + 225', 120, 'Every 120, 2 buses: Osečnice, Lomy :05 in even hours as 204 to Rychnov, centre, 34 minutes, on at :43 as 225 to Častolovice, 30 minutes; Častolovice :48 in odd hours as 225 to '
     'Rychnov, railway station, 28 minutes; Rychnov, railway station :07 in odd hours as 204 to Osečnice, Lomy, 38 minutes. The stop at Rychnov, centre is on the way, so it is typed on the real minute (no − 1).',
     leg(OL, RS, '16:05', '16:05', core_to=SK), leg(RS, CA, '16:43', '16:43', L='225', core_to='Lupenice, horní', notvia=[SK], tp=True),
     leg(CA, RZ, '15:48', '15:48', L='225', notvia=[SK]), leg(RZ, OL, '17:07', '15:15', knot=SN, core_to='Osečnice')))

CUR = '205'; ZH, NK = 'Zdobnice, hotel', 'Rokytnice v Orlických horách, Nebeská Rybná, konečná'
line(CUR, [RS, 'Liberk, Bělá', 'Zdobnice, Souvlastní', ZH],
 'Rychnov – Liberk – Nebeská Rybná – Zdobnice on the real minutes: three rounds out by Jahodov and back by Javornice, Jaroslav, and the 17:15 out by Jaroslav. One bus comes from Rokytnice as 201 and runs on at Nebeská Rybná '
 'as 205 by Kunčina Ves, Kovárna; passengers stay on.',
 sim('205', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, centre 13:02, 15:10 and 18:50 by Jahodov to Zdobnice, hotel, 62 minutes; Zdobnice 11:55, 14:08 and 16:17 back to the railway station, 37 minutes. The 18:50 brings the bus for the 11:55.',
     leg(RS, ZH, ['13:02', '15:10', '18:50'], '15:10', via=['Jahodov, křižovatka']), ex(ZH, RZ, ['11:55', '14:08', '16:17'], '14:08')),
 sim('201 + 205', 480, 'Every 480 on the real minutes, 1 bus: Rokytnice, railway station 15:15 as 201 by Hamernice to Nebeská Rybná, 11 minutes, straight on as 205 (15:27) to Rychnov, railway station, 28 minutes; Rychnov, railway '
     'station 17:15 as 205 by Jaroslav to Zdobnice, 49 minutes; then empty to Rokytnice, 25 minutes.',
     ex(RO, NK, ['15:15'], '15:15@Rokytnice', L='201'), run_on('205', NK, RZ, '15:27', '15:27'), ex(RZ, ZH, ['17:15'], notvia=['Jahodov, křižovatka']), empty(ZH, RO, 25)))

CUR = '206'; KA = 'Zdobnice, Kačerov, odbočka Prorubky'
line(CUR, [RZ, 'Liberk, obecní úřad', KA],
 'A loop from Rychnov every two hours: out by Javornice and Liberk, obecní úřad to Kačerov, back at once by Kunčina Ves, Rampuše and Liberk, Hláska. The real 19:16 goes out through Jaroslav and ends at Kunčina Ves; here the 19:08 runs instead and stops at the turn-off to Jaroslav (19:22).',
 sim('206', 120, 'Every 120, 1 bus: Rychnov, railway station :08 in odd hours – Liberk – Kačerov – Kunčina Ves – Liberk – Rychnov, 61 minutes round. Kačerov is on the way and gets no time.',
     leg(RZ, RZ, '17:08', road(('17:08', RZ, KA), ('17:38', KA, RZ), wait=1), core_to=KA)))

CUR = '207'; LB = 'Libel, obecní úřad'
line(CUR, [RZ, 'Černíkovice, zámek', 'Lično, náves', LB, CA],
 'One bus from Rychnov by Černíkovice and Lično: in turn a loop to Libel and straight back, and a run on to Častolovice and back the same way. Really the loops leave at 14:10 and 19:05 and the '
 'runs to Častolovice at 15:02 and 17:07; one trip from Lično and one to Rychnov also serve Kostelec.',
 sim('207', 160, 'Every 160, 1 bus: Rychnov, railway station 14:10 and 16:50 round by Černíkovice, Lično and Libel to Rychnov, centre, 52 minutes; Rychnov, railway station 15:07 and 17:47 to '
     'Častolovice, 39 minutes; Častolovice 13:25 and 16:05 back, 43 minutes.',
     leg(RZ, RS, '14:10', road(('14:10', RZ, LB), ('14:53', LB, RS), wait=1), core_to=LB, notvia=[CA]), leg(RZ, CA, '15:07', '15:02'), leg(CA, RZ, '16:05', '14:12')))

CUR = '208'
line(CUR, [RN, VN, 'Doudleby nad Orlicí, u váhy', KO],
 'Rychnov – Vamberk – Doudleby – Kostelec, every two hours; line 200 (Pardubicko) runs on the same road in the hours between.',
 sim('208', 120, 'Every 120, 1 bus: Rychnov, hospital :02 in odd hours to Kostelec, 26 minutes; Kostelec :30 in even hours back, 25 minutes.',
     leg(RN, KO, '15:02', '15:02'), leg(KO, RN, '16:30', '14:32')))

CUR = '219'; KZ = 'Kvasiny, zámek'
line(CUR, [RZ, 'Lukavice, škola', KZ],
 'Shift bus Rychnov – Lukavice – Kvasiny, zámek. The trips that turn at Lukavice, horní (16:27, back 16:50) are slots of the town line 665282.',
 sim('219', 480, 'Every 480 on the real minutes, 1 bus: Rychnov 13:00 to Kvasiny, zámek, 30 minutes; Kvasiny 14:21 back, 26 minutes.',
     ex(RZ, KZ, ['13:00']), ex(KZ, RZ, ['14:21'])))

CUR = '220'; SY, PA = 'Synkov-Slemeno, Synkov, kříž', 'Hřibiny-Ledská, Paseky'
R220 = road(('13:27', RN, SY), ('6:42', SY, KO))
line(CUR, [RN, SY, CA, KO],
 'Rychnov – Synkov – Častolovice – Kostelec, two trips to Kostelec (13:27 and 14:25) and back at 15:00, on the real minutes. The 13:27 goes by Častolovice, škola and Hřibiny-Ledská, Paseky, on the road of the morning bus: it also '
 'stands for the school round Častolovice 13:30 – Paseky – 13:44. Its bus then runs the 17:42 of 222 to Lhoty u Potštejna.',
 sim('220', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, hospital 14:25 by Častolovice, railway station to Kostelec, 34 minutes; Kostelec 15:00 back, 38 minutes. Really the 15:00 ends at the railway station.',
     ex(RN, KO, ['14:25']), leg(KO, RN, '15:00', road(('15:00', KO, RZ), ('4:55', RZ, RN)), core_to=RZ, lay=1)),
 sim('220 Paseky + 222', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, hospital 13:27 by Synkov and Paseky to Kostelec, ' + str(R220[1]) + ' minutes; Kostelec 17:42 as 222 to Lhoty u Potštejna, 22 minutes; Lhoty 18:06 back to Kostelec, '
     '19 minutes; Kostelec 19:12 to Rychnov, 38 minutes. The 18:06 and the 19:12 have no real bus. Everyone gets off at Kostelec; apart the two trips need 2 buses.',
     leg(RN, KO, '13:27', R220), ex(KO, 'Lhoty u Potštejna, náves', ['17:42'], L='222'), leg('Lhoty u Potštejna, náves', KO, '18:06', '4:20', L='222'), leg(KO, RN, '19:12', road(('15:00', KO, RZ), ('4:55', RZ, RN)), core_to=RZ)))

CUR = '225'
line(CUR, [CA, KO, RZ, 'Skuhrov nad Bělou, Klečkov', DZ],
 'Častolovice – Kostelec – Tutleky – Rychnov – Skuhrov – Uhřínov – Deštné, every two hours. In the hours between, the buses Častolovice – Rychnov are on card 204, so Častolovice – Rychnov runs once an hour. '
 'The shift bus from Častolovice to Škoda Auto is a line of its own.',
 sim('225', 120, 'Every 120, 2 buses: Častolovice :48 in even hours – Kostelec – Rychnov – Skuhrov – Uhřínov – Deštné, 95 minutes; Deštné :54 in even hours back (not by Uhřínov village), 79 '
     'minutes.', leg(CA, DZ, '14:48', '14:48', knot=RZ, core_to='Skuhrov nad Bělou, Klečkov'), leg(DZ, CA, '14:54', '14:54', core_to=RZ)),
 sim('225 Škoda', 480, 'Every 480 on the real minutes, 1 bus: Častolovice 12:45 to Kvasiny, Škoda Auto, 45 minutes; Škoda Auto 14:25 back, 48 minutes.',
     ex(CA, KS, ['12:45']), ex(KS, CA, ['14:25'])))

CUR = '260'; DR, DA = 'Dobré, Rovné, klubovna', 'Dobré, autobusová stanice'
line(CUR, [RZ, SK, DA, DB],
 'Rychnov – Solnice – Kvasiny – Skuhrov – Dobré – Dobruška every two hours, and one bus between Dobruška, Dobré and Rovné, in turn to Rovné and by the hamlets of Podbřezí to Dobré. The real 14:04 from Skuhrov by Brocná to Solnice (14:22) has no slot; Brocná has its buses to Solnice at 13:11 and 15:11.',
 sim('260', 120, 'Every 120, 2 buses: Rychnov :15 in even hours to Dobruška, 63 minutes; Dobruška :40 in even hours back, 65 minutes.',
     leg(RZ, DB, '14:15', '14:15'), leg(DB, RZ, '16:40', '12:35')),
 sim('260 Rovné', 480, 'Every 480 on the real minutes, 1 bus: Dobruška 13:30, 15:45 and 17:45 to Rovné, 23 minutes; Rovné 14:03, 16:10 and 18:10 back, 23 minutes; Dobruška 14:50, 16:35 and 19:45 by Podbřezí to Dobré, 20 minutes; '
     'Dobré 15:12, 16:57 and 20:10 by Podbřezí back, 23 minutes. The real 17:45 ends at Dobré and the real bus out by Podbřezí is the 15:12; the 16:35, the 16:57 and the 18:10 have no real bus.',
     leg(DB, DR, ['13:30', '15:45', '17:45'], '15:45', core_to=DA, notvia=[RZ, 'Podbřezí, Lhota']), leg(DR, DB, ['14:03', '16:10', '18:10'], '16:10'),
     leg(DB, DA, ['14:50', '16:35', '19:45'], '15:12@Dobruška', via=['Podbřezí, Lhota']), leg(DA, DB, ['15:12', '16:57', '20:10'], '15:12@Dobré', via=['Podbřezí, Lhota'], notvia=[RZ])))

CUR = '261'; TV, VO = 'Trnov, náves', 'Voděrady, náves'
line(CUR, [RZ, SN, 'Byzhradec', TV, OP],
 'Rychnov – Kvasiny, Škoda Auto – Solnice – Byzhradec – Voděrady – Opočno, every two hours. Every bus goes past Škoda Auto, and out also by Voděrady, as the shift buses do (Škoda Auto 13:29 '
 'and 14:21); the other real trips go straight. The two shift links that meet at Trnov at 13:53 are lines of their own, '
 'and so is the round Solnice – Opočno – Rychnov at 15:36, back by Zádolí and Záhornice, whose bus first runs '
 'the 14:32 of 204. The last real bus from Opočno, the 19:06, ends at Voděrady; here the 19:01 goes straight on to Rychnov.',
 sim('261', 120, 'Every 120, 1 bus: Rychnov :10 in even hours to Opočno, 49 minutes; Opočno :01 in odd hours back, 40 minutes.',
     leg(RZ, OP, '14:10', '14:10', knot=SN), leg(OP, RZ, '15:01', '13:01')),
 sim('261 Voděrady', 480, 'Every 480 on the real minutes, 1 bus: Kvasiny, Škoda Auto 13:34 by Solnice and Trnov to Voděrady, 19 minutes; Voděrady 13:55 back, 20 minutes.',
     ex(KS, VO, ['13:34@Kvasiny']), ex(VO, KS, ['13:55@Voděrady'])),
 sim('204 + 261', 480, 'Every 480 on the real minutes, 1 bus: Solnice 14:32 as 204 to Osečnice, Lomy, 25 minutes, and at once back (14:57), 23 minutes; Solnice 15:36 as 261 to Opočno, 22 minutes; Opočno 16:01 by Záhornice and Zádolí to '
     'Rychnov, railway station, 39 minutes. Everyone gets off at Solnice; apart the two rounds need 2 buses.',
     ex(SN, OL, ['14:32'], L='204'), ex(OL, SN, ['14:57'], L='204', lay=0), ex(SN, OP, ['15:36']), ex(OP, RZ, ['16:01'])),
 sim('261 Trnov + 266', 480, 'Every 480 on the real minutes, 1 bus: Dobruška 13:34 by Opočno to Trnov, 19 minutes; Trnov 13:55 back by Zádolí and Záhornice, 22 minutes; Dobruška 15:10 as 266 by Dobřany and Nedvězí to Deštné, 55 minutes; '
     'then empty to Dobruška, 37 minutes. The real 266 runs once a day, at 7:10; the 15:10 has no real bus.',
     ex(DB, TV, ['13:34@Dobruška']), ex(TV, DB, ['13:55@Trnov']), leg(DB, DZ, '15:10', '7:10', L='266'), empty(DZ, DB, 37)))
CUR = '266'; line(CUR, [DB, 'Bohdašín', 'Dobřany', DZ], 'One trip a day, Dobruška 7:10 by Janov, Dobřany and Nedvězí to Deštné; no other bus serves Nedvězí. It is on card 261, line 261 Trnov + 266.')

CUR = '265'; VZ, VJ = 'Voděrady, zastávka', 'Voděrady, Ježkovice'
line(CUR, [RZ, 'Lično, náves', VO, OP, DB],
 'Rychnov – Lično – Voděrady – Přepychy – Opočno – Dobruška, once an hour. There are two roads at Voděrady: straight by the main-road stop, or round Ježkovice, Vyhnanice and Nová Ves. Each bus goes out '
 'one road and back the other, as the real ones do. The real 12:28 from Dobruška also goes round by Černíkovice, zámek (13:18), where 207 and 210 stop.',
 sim('265', 120, 'Every 120, 1 bus: Rychnov, railway station :43 in odd hours straight to Opočno and Dobruška, 47 minutes; Dobruška :32 in even hours back round Ježkovice, 68 minutes. The bus turns in 2 minutes at Dobruška and in 3 at Rychnov.',
     leg(RZ, DB, '15:43', '15:43', core_to=VO, notvia=[VJ]), leg(DB, RZ, '14:32', '14:28', knot=OP, core_to='Lično, náves', via=[VJ])),
 sim('265 Ježkovice', 120, 'Every 120, 1 bus: Rychnov, railway station :31 in even hours round Ježkovice to Opočno and Dobruška, 66 minutes; Dobruška :39 in odd hours by Opočno (:46) straight back, 49 minutes. The bus turns in 2 minutes at Dobruška and in 3 at Rychnov.',
     leg(RZ, DB, '12:31', '12:24', core_to=OP, via=[VJ]), leg(DB, RZ, '13:39', road(('12:28', DB, OP), ('15:40', OP, RZ)), knot=OP, via=[VZ], knot_rt=7)))

CUR = '931'; CT, UB = 'Česká Třebová, Terminál Jana Pernera', 'Ústí nad Orlicí, autobusové nádraží'
line(CUR, [RN, VN, 'Potštejn, pila', UB, CT],
 'The Transdev buses of 931, Rychnov – Vamberk – Potštejn – Ústí nad Orlicí – Česká Třebová; the BusLine buses of the same number are on Orlickoústecko.',
 sim('931', 240, 'Every 240, 1 bus: Rychnov, hospital 12:22 and 16:22 by Doudleby and Záměl to Česká Třebová, 76 minutes; Česká Třebová 14:22 and 18:22 back, 81 minutes.',
     leg(RN, CT, '16:22', '16:22'), leg(CT, RN, '14:22', '14:22', core_to=RZ)),
 sim('931 Ústí', 480, 'Every 480 on the real minutes, 1 bus: Rychnov, hospital 14:00 to Ústí nad Orlicí, bus station, 51 minutes; Ústí 15:27 back, 48 minutes.',
     ex(RN, UB, ['14:00'], notvia=[CT]), ex(UB, RN, ['15:27'], notvia=[CT])))

CUR = '115'
line(CUR, [RN, VN, KO, CA, TN, 'Třebechovice pod Orebem, Masarykovo náměstí', HK],
 'Rychnov – Vamberk – Kostelec – Častolovice – Týniště – Třebechovice – Hradec Králové on the real minutes. Really the 11:47 goes by Tutleky instead of Vamberk and by Blešno and '
 'Nepasice instead of Běleč, the 11:30 from Hradec Králové by Vamberk, and the 14:20 by Blešno and Nepasice and from Kostelec straight to Rychnov.',
 sim('115', 480, 'Every 480 on the real minutes, 2 buses: Rychnov, hospital 11:47, 14:30 and 17:50 to Hradec Králové, 94 minutes; Hradec Králové 11:30, 14:20 and 16:55 back by Tutleky, 81 minutes. The 17:50 has no real bus; it brings the bus for the 11:30.',
     leg(RN, HK, ['11:47', '14:30', '17:50'], '14:30'), ex(HK, RN, ['11:30', '14:20', '16:55'], '16:55', core_to=RZ)))

# ------------------------------------------------------------------------------------------------ Kostelec nad Orlicí
CUR = '221'
line(CUR, [KO, CA, 'Olešnice, prodejna', 'Hřibiny-Ledská, Velká Ledská'],
 'A loop from Kostelec by Častolovice, Hřibiny, Ledská, Olešnice and Čestice back to Kostelec, four times on the real minutes. Really the second one starts and ends at Častolovice (14:22); here the bus comes from Kostelec.',
 sim('221', 480, 'Every 480 on the real minutes, 1 bus: Kostelec 13:15, 14:15, 15:37 and 17:15, 42 minutes round. The 14:15 is at Častolovice, railway station at 14:22.',
     leg(KO, KO, ['13:15', '14:15', '15:37', '17:15'], '13:15', core_to='Olešnice, prodejna')))

CUR = '222'; CH = 'Choceň, železniční stanice'
line(CUR, [KO, BP, 'Koldín', CH],
 'Kostelec – Kostelecká Lhota – Borovnice – Koldín – Choceň, once an hour. Really the 17:42 and the 18:42 from Kostelec end at Lhoty u Potštejna: the 17:42 there is on card 220, line 220 Paseky + 222, and 227 comes at 18:50.',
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
 'Dobruška – Pohoří – Opočno – Přepychy – Bolehošť – Křivice, two trips each way. Only the 12:18 really runs from Dobruška, and it goes by Očelice instead of Přepychy; the 14:38 and both trips back '
 'start and end at Opočno.',
 sim('270', 480, 'Every 480, 1 bus: Dobruška 12:18 and 14:19 by Pohoří to Opočno (12:37 and 14:38, the real minutes) and Křivice, 40 minutes; Křivice 13:04 and 15:14 back by Opočno, 36 minutes.',
     leg(DB, KH, ['12:18', '14:19'], road(('12:18', DB, OP), ('14:38', OP, KH)), core_to='Bolehošť, škola', knot=None), ex(KH, DB, ['13:04', '15:14'], '6:54', core_to=OP)))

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
 'A loop round Rychnov from the hospital, every two hours. Really the loops run at 12:24, 14:05, 14:50 and 15:35, and the first one goes on to Litohrady and back, where 207 runs.',
 sim('MHD Rychnov 665283', 120, 'Every 120, 1 bus: hospital :05 in even hours – Staré náměstí – Draha – Lidické náměstí – Penny market – railway station – hospital, 30 minutes.',
     leg(RN, RN, '14:05', '14:05', core_to=RZ)))

CUR = '665021'; KD, PO = 'Kostelec nad Orlicí, Kozodry', 'Kostelec nad Orlicí, Povidlov'
line(CUR, [KO, KD],
 'The town bus of Kostelec, timetable from 1 January 2027, on the real minutes: náměstí – Na Skále – Kostelecká Lhota – Kozodry and back, then a loop round the town. Every bus back makes the loop, also by Technické služby; really '
 'the loops are at 13:06 and 14:36.',
 sim('MHD Kostelec nad Orlicí', 480, 'Every 480 on the real minutes, 1 bus: náměstí 12:27, 13:28 and 15:00 to Kozodry, 15 minutes; Kozodry 12:44, 13:50 and 15:17 by náměstí and round the town to náměstí, 43 minutes. The 15:17 has no real bus.',
     leg(KO, KD, ['12:27', '13:28', '15:00'], '12:27', lay=1), leg(KD, KO, ['12:44', '13:50', '15:17'], road(('12:45', KD, PO), ('14:36', PO, KO)))))

CUR = '665271'; PV, RA = 'Týniště nad Orlicí, Petrovičky, autoservis', 'Týniště nad Orlicí, Rašovice, škola'
line(CUR, [TN, KH, RA],
 'The town lines 271 and 273 of Týniště, run in turn by one bus on the real minutes: as 273 to Petrovičky, then as 271 by Křivice to Rašovice. Everyone gets off at náměstí in between. Really 271 also runs at 14:05 round Lípa and at 14:42 to '
 'Posádková správa (Monday to Thursday), and the 15:40 turns at Křivice.',
 sim('MHD Týniště 271 + 273', 480, 'Every 480 on the real minutes, 1 bus: náměstí 13:00, 14:20 and 15:15 as 273 to Petrovičky, 12 minutes, back 13:13, 14:33 and 15:28, 9 minutes; náměstí 13:35, 14:44 and 15:40 as 271 by Křivice to Rašovice, 17 '
     'minutes, back 13:53, 15:02 and 15:58, 12 minutes. The 14:44 and the 15:02 stand for the round to Posádková správa. Apart the two lines need 2 buses.',
     ex(TN, PV, ['13:00', '14:20', '15:15'], L='665273', lay=1), ex(PV, TN, ['13:13', '14:33', '15:28'], L='665273', lay=1),
     leg(TN, RA, ['13:35', '14:44', '15:40'], '13:35', core_to='Týniště nad Orlicí, Křivice, hřiště'), leg(RA, TN, ['13:53', '15:02', '15:58'], '13:53', lay=1)))
CUR = '665273'; line(CUR, [TN, PV], 'On the card of MHD Týniště 271: one bus runs both lines in turn.')

c['lines'] = LINES; c['cross_trips'] = CROSS
c['unmodelled'] = {
 '209': 'Two trips a day, Rokytnice 6:51 to Vamberk and Vamberk 22:55 back. Its stops are on 201, 202 and 981 here and on 982 (Orlickoústecko).',
 '217': 'One trip a day, Rychnov 22:37 by Dlouhá Ves and Peklo to Vamberk, which runs on as 209. All its stops are on MHD Rychnov 665281.',
 '338': 'Two trips a day, both one way: České Meziříčí 4:55 to Nové Město and Nové Město 12:37 by České Meziříčí and Černilov to Hradec Králové. On its road run 263 and 313 here, 305 and 337 (Náchodsko) and 112 '
        '(Hradecko · Jičínsko).'}
c['coverage_exceptions'] = {
 S('Králova Lhota, u Javůrků', '338'): 'One trip a day, the 12:37 from Nové Město. The other stop of Králova Lhota is on 313.',
 S('Divec, obecní úřad', '338'): 'On this page one trip a day, the 12:37 from Nové Město. The other stop of Divec, at the turn-off, is on 111, and town line 5 of Hradec Králové runs to Divec.',
 S('Lípa nad Orlicí, MŠ', '665271'): 'One trip a day, the 14:05 round Lípa. The other stops of Lípa are on 210 and 115.',
 S('Lípa nad Orlicí, u Bartošů', '665271'): 'One trip a day, the 14:05 round Lípa. The other stops of Lípa are on 210 and 115.',
 S('Posádková správa', '665271'): 'In the afternoon one round from Monday to Thursday, 14:42 from náměstí and 15:06 back; besides an early one at 5:30.'}
# ---- one entry per line whose typed departures differ from the real ones: what is typed, what has no slot, what has no real bus; the other way
c['owner_checks'] = [
 ['115', 'The 12:49 from Častolovice by Vamberk to Rychnov has no slot; 225, 208 and 200 run on its road within about half an hour.', 'a line of its own for it, every 480, back empty, 1 bus more.'],
 ['202', 'Typed every 90, five or six times each way as really, but off the real minutes: eight of the ten real trips are 15 to 41 minutes from a slot.',
  'every 60 on the real minutes (Rychnov :42, Žamberk :35), eight times each way, 2 buses instead of 1.'],
 ['207', 'Typed every 160, three or four times on each part in the afternoon; only the 14:10 and the 15:02 are within 10 minutes of a slot. The real ones are at 13:24 (from Lično), 14:10, 15:02, 17:07 and 19:05 out and 14:12 (from '
  'Kostelec), 14:53 and 19:35 (from Libel) and 16:25 back.', 'the real minutes on two lines every 480 (15:02 and 17:07 to Častolovice, the loops 14:10 and 19:05), 3 buses instead of 1.'],
 ['208', 'Typed every 120. The 14:02 from Kostelec has no slot, and the 19:17 from Rychnov is 15 minutes from one.', 'the real departures, every 480 with three times each way, 2 buses instead of 1.'],
 ['210', 'Typed every 120. The 12:53 from Rychnov to Lično and the 13:06 from Křivice, the end of the loop 12:40, have no slot; the 17:15 to Lično is 15 minutes from the slot to Solnice.', 'the loop and the run to Solnice as two lines every 120, 2 buses instead of 1.'],
 ['211', 'The 17:37 ends in the game at Borohrádek; its passengers to Čermná change to 223 (18:04).', '211 every 120 on to Velká Čermná, all its minutes moved by about 10, also 1 bus.'],
 ['222', 'The 14:07 from Kostelec to Kozodry has no slot; the town bus of Kostelec runs there at 13:28 and 15:00.', 'a line for it, every 480, back empty, 1 bus more.'],
 ['225', 'Between Rychnov and Deštné four trips each way are typed; really five go up and four come down, as buses sleep at Deštné. The 13:48 from Častolovice, which really goes on to Deštné, ends in the game at Rychnov, and the 13:52 and the 17:54 from Deštné are an hour from a slot '
  '(12:54, 14:54, 16:54, 18:54).',
  'a line Rychnov 14:16 – Deštné – 17:54 back, every 480, 1 bus more.'],
 ['260', 'The 15:12 from Dobruška by Podbřezí to Rychnov is split: Podbřezí has its bus at 14:50, Rychnov at 14:40.', 'a line for the 15:12 as it runs, every 480, back empty, 1 bus more.'],
 ['261', 'Every bus of the two-hour line runs past Škoda Auto, so the real 16:25 and 18:25 from Rychnov, which go straight, are 15 minutes from a slot.',
  'the two-hour line on the straight road and the shift trips 13:01 and 14:10 on a line of their own, 1 bus more.'],
 ['263', 'Three short trips have no slot: Dobruška 13:20 and 14:00 to Opočno and 13:35 back; 111, 313 and 264 run on that road.', 'a line for them, every 480, 1 bus more.'],
 ['309', 'Typed every 40, twelve times each way between 12:00 and 20:00, with the shift bus and the buses by Provodov 15; really 13. Nine of the 21 real trips on the main road are 12 to 20 minutes from a slot.',
  'every 30 near the real minutes (Rychnov :03 and :33, Náchod :10 and :40), 16 each way, 6 buses instead of 4 on that line.'],
 ['MHD Týniště 271 + 273', 'The loop round Lípa at 14:05 has no slot, and the 14:42 to Posádková správa (Monday to Thursday) runs in the game to Rašovice.', 'a second bus for both, every 480, 1 bus more.'],
 ['210 Škoda + 275', 'Of the two morning rounds of 275 only the 9:51 is typed; the 7:00 has no slot.', 'a line for both, every 480, 1 bus more.'],
 ['665283', 'Typed every 120; the 14:50 and the 15:35 are 45 and 30 minutes from a slot.', 'the four real times, every 480, also 1 bus.']]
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

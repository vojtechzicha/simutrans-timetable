"""The line designs of the Litoměřicko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 23 Dec 2026 (timetable of Tue 12 Jan 2027) by the rules of 18-22 Dec 2026 (kb/rules/bus-sheets.md, "Simplified cards", "Spacing on a shared road";
registers/ULK/briefs/BRIEF.md): plain lines there and back on an interval (I) with at least the real number of departures each way 12:00-20:00, or the real departures every 480 (N)
for 3 trips or fewer and for shift trips. The reasoning of every line is in method-check-2026-12-22.md, every run-on in through-links.tsv.
Stop names are found by substring among the line's own stops, so a renamed stop stops the run. Edit and rerun scripts/run.py."""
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
    h = [t for t in T[L or CUR] if t['sp'] == sp]; assert len(h) == 1, (L or CUR, sp, len(h)); return h[0]
def cut(sp, fr=None, to=None, L=None):
    """the stops of one real trip, from the first call at fr to the last call at to"""
    s = trip(sp, L)['S']; i = s.index(S(fr)) if fr else 0; j = len(s) - 1 - s[::-1].index(S(to)) if to else len(s) - 1
    return s[i:j + 1]
def ins(stops, after, *new):
    """a stop list with stops put in after the first call at `after` (a stop some of the line's buses serve, others not)"""
    i = stops.index(S(after)); return stops[:i + 1] + [S(x) for x in new] + stops[i + 1:]
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        if os.environ.get('SRC'): k['src'] = f"{trip(sp)['lic']}/{sp}"          # only for checking which trip a road comes from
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
def leg8(L, *a, **k):
    """a leg run as another line: the bus changes number (its trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return leg(*a, lines=[L], **k)
    finally: CUR = me
def N(*a, **k):
    """a row typed as the real trips at its minutes (every 480), a turn of at least 2 minutes before it"""
    return leg(*a, exact=True, **{'lay': 2, **k})
def I(*a, **k):
    """a row on a plain interval, a turn of at least 2 minutes before it"""
    return leg(*a, **{'lay': 2, **k})
def I8(L, *a, **k): return leg8(L, *a, **{'lay': 2, **k})
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def empty(fr, to, rt, note='empty, everyone gets off before it'):
    """an empty run back to where the next real trip starts (untimed: the bus leaves on arrival)"""
    return dict(fr=C(fr), to=C(to), untimed=True, rt=rt, stops=[C(fr), C(to)], note=note)
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window or every == 480: d['window'] = window or ['12:00', '20:00']
    return d
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

LT, LO, LIB, RN = 'Litoměřice, autobusové nádraží', 'Lovosice, autobusové nádraží', 'Libochovice, autobusové nádraží', 'Roudnice nad Labem, autobusové nádraží'
NE, HN, SC = 'Roudnice nad Labem, nemocnice', 'Štětí, Hněvice, železniční stanice', 'Štětí, centrum'
UN, UZ, MK = 'Úštěk, náměstí', 'Úštěk, železniční stanice', 'Mšené-lázně, u kapličky'
PR, TR, LV = 'Lovosice, Průmyslová', 'Třebenice, náměstí', 'Lovečkovice'

# ------------------------------------------------------------------------------------------------ town lines
CUR = '557540'; OC, TI = 'Litoměřice, obchodní centrum', 'Litoměřice, Timo'
line(CUR, [OC, LT, 'Litoměřice, Pokratice, kaplička'],
 'Ring from the shopping centre (obchodní centrum) and the bus station through the station Litoměřice horní nádraží to Pokratice and back. '
 'Simplified: ten real buses 12:00–20:00, 12 here. Every bus of A goes by 6. ZŠ and the hospital, the real ones only in part (6. ZŠ six, the hospital two). The works Timo have their own four trips.',
 sim('MHD Litoměřice A', 60, 'Every 60 at :20 from the shopping centre, 1 bus: bus station :25, Pokratice :44, back at the bus station :56 and at the shopping centre :01; 41 minutes. The real 12:20 and 13:20 are exact.', I(OC, OC, 20, sp=23, core_to=LT)),
 sim('MHD Litoměřice A Timo', 480, 'Bus station 13:55, 14:30, 15:00 and 16:07 by the works Timo to Pokratice and back, 26 minutes, 1 bus. Three of the real four also call at 6. ZŠ and Daliborova.', N(LT, LT, ['13:55', '14:30', '15:00', '16:07'], sp=29, via=[TI])), anchor='15:00')

CUR = '557550'
line(CUR, [LT, 'Litoměřice, Pokratice, kaplička'],
 'Ring from the bus station by Stránského, Plešivecká and Revoluční to Pokratice, and back by the hospital. D runs the other way round. '
 'Simplified: 11 real buses 12:00–20:00 every 30 to 75 minutes, here every 45.',
 sim('MHD Litoměřice B', 45, 'Every 45, 1 bus: bus station 12:00, 12:45, 13:30, 14:15, 15:00 …, 30 minutes round.', I(LT, LT, '14:15', sp=29)), anchor='15:00')

CUR = '557560'
line(CUR, [LT, 'Litoměřice, Pokratice, Léčebný dům'],
 'Ring from the bus station by the hospital, Mírové náměstí and Štursova to Pokratice, Léčebný dům, and back by Masarykova and the hospital. The real bus runs every hour from 6:00 to 18:00, but not at 12:00; the 13:00 and the 14:00 also come back by Mírové náměstí.',
 sim('MHD Litoměřice C', 60, 'Every 60 at :00, 1 bus, 38 minutes round.', I(LT, LT, 0, sp=17)), anchor='15:00')

CUR = '557570'
line(CUR, [LT, 'Litoměřice, Pokratice, kaplička'],
 'Ring from the bus station by the hospital and Březinova cesta to Pokratice, and back by Plešivecká, Kamýcká and Stránského. B runs the other way round. '
 'Simplified: ten real buses 12:00–20:00 every 30 to 75 minutes, here every 45, about halfway between two buses of B.',
 sim('MHD Litoměřice D', 45, 'Every 45, 1 bus: bus station 12:20, 13:05, 13:50, 14:35, 15:20, 16:05 …, 30 minutes round.', I(LT, LT, '16:05', sp=35)), anchor='15:00')

CUR = '558001'; Z1, Z2, HR = 'Lovosice, závod 1', 'Lovosice, závod 2', 'Lovosice, hřbitov'
line(CUR, [Z2, LO, HR],
 'From the chemical works by the bus station and the railway stop (Lovosice, železniční zastávka) to the cemetery and back. '
 'Simplified: six real buses out and five back 12:00–20:00. Every bus runs to závod 2 and by Purkyňova, Svatopluka Čecha and the shopping centre, the real ones only in part. The real 13:05 and 13:45 also call at Průmyslová, which is on 652 and 661.',
 sim('MHD Lovosice', 60, 'Every 60, 1 bus: závod 2 :04 (závod 1 :05, bus station :14), 22 minutes; cemetery :35 (bus station :48), 24 minutes.',
     I(Z2, HR, 4, stops=[S(Z2)] + cut(21), rt=22, core_to=LO), I(HR, Z2, 35, stops=cut(14) + [S(Z2)], rt=24, core_to=LO)), anchor='15:00')

CUR = '686'; ZI, GL = 'Roudnice nad Labem, Žižkova', 'Roudnice nad Labem, Glazura'
line(CUR, [ZI, RN, GL],
 'Town line Žižkova – sídliště – hospital – bus station – railway station – Glazura every hour. The real 13:13 goes by Čihadla (on 635), and the short 13:04 from ČSAD by Hornická has no slot (467 stops at Hornická).',
 sim('MHD Roudnice nad Labem', 60, 'Every 60, 1 bus: Žižkova :13, 22 minutes; Glazura :45, 25 minutes.', I(ZI, GL, 13, sp=119, core_to=RN), I(GL, ZI, 45, sp=120)), anchor='15:00')

CUR = '639'; SZ, SR = 'Štětí, železniční stanice', 'Štětí, Stračí'
line(CUR, [HN, SC, SZ],
 'The shuttle between the railway station in Hněvice, across the Elbe, and the town of Štětí with its own railway station, twice an hour. '
 'Simplified: the real buses run at these minutes 13:42–18:58, ten each way. The :14 from Hněvice and the :34 back go straight by prádelna, the :42 by Stračí, where one real bus goes each way, and the :58 back by Okružní, sídliště and Ostrovní, where two real ones go each way. '
 'From Hněvice these three stops have no bus of their own: one stays on the :42 through the railway station (20 minutes to Okružní). '
 'At Hněvice the :42 takes the passengers of the R20 from Praha (:36), and the bus that comes in at :09 those for the R20 to Praha (:20).',
 sim('MHD Štětí', 60, 'Every 60, 1 bus. Hněvice :14 straight to Štětí, railway station, 10 minutes; back :34 straight, 7 minutes; Hněvice :42 by Stračí, 14 minutes; back :58 by Okružní, 11 minutes. It turns at Hněvice in 1 minute at :41, as in the timetable.',
     I(HN, SZ, 14, sp=111), I(SZ, HN, 34, sp=118), I(HN, SZ, 42, stops=cut(109) + ['Štětí, Stračenská', 'Štětí, hotelový dům', 'Štětí, železniční přejezd', S(SZ)], rt=14, lay=1), I(SZ, HN, 58, sp=124)), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Litoměřice to the north
CUR = '621'; VZ, SK = 'Velké Žernoseky', 'Žitenice, Skalice'
line(CUR, [VZ, 'Litoměřice, u pošty', SK],
 'Velké Žernoseky – Malíč – Michalovice – Litoměřice – Žitenice – Skalice every hour, on the real minutes. The bus does not call at the bus station; u pošty and Daliborova are its stops in the town. '
 'The real 17:29 ends in the town, and the 18:11 from Litoměřice goes by Žalhostice, the road of 628.',
 sim('621', 60, 'Every 60, 1 bus: Velké Žernoseky :29, 25 minutes; Skalice :04, 24 minutes. It turns at Velké Žernoseky in 1 minute, as in the timetable.', I(VZ, SK, 29, sp=113, core_to='Litoměřice, u pošty', lay=1), I(SK, VZ, 4, sp=154, core_to='Litoměřice, u pošty')), anchor='15:00')

CUR = '628'; LB = 'Libochovany, točna'
line(CUR, [LT, 'Píšťany', VZ, LB],
 'Litoměřice – Žalhostice – Píšťany – Velké Žernoseky – Libochovany. On the way out the bus also goes up to Malíč and Michalovice, as the real one does. '
 'Simplified: the real buses leave Litoměřice at 13:09, 14:24, 15:34 and 16:34, the last two only to Velké Žernoseky; back from Libochovany at 13:48 and 15:03 and from Velké Žernoseky at 15:59.',
 sim('628', 80, 'Every 80, 1 bus: Litoměřice 13:09, 14:29, 15:49, 17:09 …, 39 minutes; Libochovany 13:50, 15:10, 16:30, 17:50 …, 30 minutes.', I(LT, LB, '13:09', sp=153, core_to=VZ), I(LB, LT, '13:50', sp=154)), anchor='15:00')

CUR = '620'; TL = 'Hlinná, Tlučeň'
line(CUR, [LT, 'Hlinná', TL],
 'Litoměřice – Pokratice – Hlinná – Tlučeň, three buses each way in the afternoon. It is the detour timetable, which runs to the end of the timetable year (11 December 2027): towards Hlinná the buses go round by Mentaurov and Lbín. '
 'The real 13:50 still goes straight, the 17:25 ends at Hlinná, and the 14:11 and the 15:46 back do not call at Hlinná; here every bus runs the whole road.',
 sim('620', 480, 'Litoměřice 13:50, 15:15 and 17:25, 28 minutes; Tlučeň 14:20, 15:46 and 17:55, 19 minutes; 1 bus. The real buses leave Tlučeň at 14:11 and 15:46 and Hlinná at 17:49.',
     N(LT, TL, ['13:50', '15:15', '17:25'], sp=111, core_to='Hlinná'), I(TL, LT, ['14:20', '15:46', '17:55'], sp=106)))

CUR = '622'; RY = 'Malečov, Rýdeč'
line(CUR, [LT, RY], 'Litoměřice – Žitenice – Staňkovice – Rýdeč. The real buses leave Litoměřice at 12:06 and 16:06 and Rýdeč at 12:27 and 16:27.',
 sim('622', 240, 'Every 240, 1 bus: Litoměřice 12:06, 16:06, 19 minutes; Rýdeč 12:27, 16:27, 19 minutes.', I(LT, RY, '12:06', sp=153), I(RY, LT, '12:27', sp=154)), anchor='13:00')

CUR = '623'; BO, MY, TB = 'Bohušovice nad Ohří, železniční stanice', 'Chudoslavice, Myštice, rozcestí 0.5', 'Ploskovice, Těchobuzice'; SM = 'Staňkovice, mlýn'
line(CUR, [BO, LT, 'Ploskovice', 'Třebušín', LV],
 'Bohušovice – Terezín – Litoměřice – Ploskovice – Třebušín – Lovečkovice every hour, on the real minutes. Between Ploskovice and Chudoslavice the real buses take one of two roads, by Těchobuzice or by the Myštice turn; here they take turns. '
 'The stop Staňkovice, mlýn is served only on call in reality. From Litoměřice to Ploskovice 624 runs half an hour later. At Bohušovice it leaves 7 minutes after the R20 from Praha (:52) and comes in 7 minutes before the R20 to Praha (:03).',
 sim('623 Myštice', 120, 'Every 120, 1 bus: Bohušovice 12:59, 14:59, 16:59, 18:59 (Litoměřice :14), 53 minutes; Lovečkovice 12:03, 14:03, 16:03, 18:03 (Litoměřice :43), 53 minutes.', I(BO, LV, '14:59', sp=121, via=[MY], core_to=LT), I(LV, BO, '14:03', sp=154, via=[MY], core_to=LT)),
 sim('623 Těchobuzice', 120, 'Every 120, 1 bus: Bohušovice 11:59, 13:59, 15:59, 17:59, 19:59, 53 minutes; Lovečkovice 13:03, 15:03, 17:03, 19:03, 53 minutes.',
     I(BO, LV, '15:59', sp=123, stops=ins(cut(123), 'Chudoslavice', SM), via=[TB], core_to=LT), I(LV, BO, '17:03', sp=128, stops=ins(cut(128), 'Staňkovice, rozcestí', SM), via=[TB], core_to=LT)), anchor='15:00')

CUR = '624'; LS, KM = 'Liběšice', 'Kamýk'
line(CUR, [LT, 'Ploskovice', 'Býčkovice', LS],
 'Litoměřice – Ploskovice – Býčkovice – Soběnice – Liběšice every hour, and between two rounds the same bus runs as 629 to Kamýk. Both on the real minutes; everyone changes at Litoměřice. '
 'Simplified: the real 17:47 ends at Soběnice and the 18:47 at Býčkovice, where the 19:19 starts; 629 has no real bus at 12:11, 17:11 and 19:11.',
 sim('624 + 629', 60, 'Every 60, 2 buses instead of 3 on two lines apart. As 624 Litoměřice :47, 40 minutes; Liběšice :29, 39 minutes. As 629 Litoměřice :11, 16 minutes; Kamýk :28, 16 minutes. It turns at Kamýk in 1 minute, as in the timetable.',
     I(LT, LS, 47, sp=111, core_to='Býčkovice'), I(LS, LT, 29, sp=118), I8('629', LT, KM, 11, sp=111), I8('629', KM, LT, 28, sp=112, lay=1)), anchor='15:00')
CUR = '629'; line(CUR, [LT, KM], 'It is on the card of 624.')

CUR = '627'; DN = 'Liběšice, Dolní Nezly'
line(CUR, [LT, 'Trnovany', 'Ploskovice', 'Třebušín', DN],
 'Litoměřice – Trnovany – Ploskovice – Třebušín – Řepčice – Kotelice – Dolní Nezly, and back by Býčkovice, Velký Újezd and Křešice. '
 'Simplified: seven real trips on four roads (out 12:20 straight to Dolní Nezly, 13:28 by Křešice, 13:48 to Trnovany, 14:38 by Trnovany to Řepčice; back 12:33 and 15:01 by Křešice, 14:13 straight). Dolní Nezly and Dolní Řepčice also have 624.',
 sim('627', 120, 'Every 120, 1 bus: Litoměřice 13:28, 15:28, 17:28, 19:28, 34 minutes; Dolní Nezly 12:43, 14:43, 16:43, 18:43 (Třebušín :59), 43 minutes.', I(LT, DN, '13:28', sp=105, core_to='Trnovany'), I(DN, LT, '14:43', sp=152)), anchor='14:00')

# ------------------------------------------------------------------------------------------------ Litoměřice to Štětí and Roudnice
CUR = '625'
line(CUR, [LT, 'Trnovany', 'Polepy, železniční stanice', 'Hoštka', SC, HN],
 'Litoměřice – Trnovany – Křešice – Polepy – Hoštka – Štětí – Hněvice every two hours, on the real minutes (three buses out and four back 12:00–20:00). At Hněvice the bus from Úštěk (633) comes in 5 minutes before it. '
 'Every bus goes by Křešice, Kolonie and školka, which only the real 12:46 out and the 12:13 back do.',
 sim('625', 120, 'Every 120, 2 buses: Litoměřice 12:48, 14:48, 16:48, 18:48, 57 minutes; Hněvice 12:13, 14:13, 16:13, 18:13, 56 minutes.', I(LT, HN, '14:48', sp=109), I(HN, LT, '14:13', sp=110)), anchor='15:00')

CUR = '626'; RA = 'Štětí, Radouň'
line(CUR, [LT, 'Křešice', 'Polepy, železniční stanice', RA],
 'Litoměřice – Křešice – Encovany – Hrušovany – Polepy – Drahobuz – Julčín – Snědovice – Radouň every hour, on the real minutes. The real buses run at 13:10–17:10 and back at 12:05 and 14:05–16:05, five and four; here all afternoon.',
 sim('626', 60, 'Every 60, 2 buses: Litoměřice :10, 44 minutes; Radouň :05, 45 minutes.', I(LT, RA, 10, sp=115), I(RA, LT, 5, sp=114)), anchor='15:00')

CUR = '684'; HOR = 'Litoměřice, železniční stanice horní nádraží'
line(CUR, [NE, RN, 'Chodouny', 'Křešice', LT, HOR],
 'Roudnice – Chodouny – Křešice – Litoměřice every hour, on the real minutes. The real 14:42 from Litoměřice is one bus more; it goes by Polepy and has no slot (625, 626 and 636 serve Polepy). At Litoměřice, horní nádraží it comes in 3 minutes before the U11 to Lovosice (:43) and leaves 2 minutes after the one from Lovosice (:10).',
 sim('684', 60, 'Every 60, 2 buses: Roudnice, hospital :01 (bus station :08), 39 minutes; Litoměřice, horní nádraží :12 (bus station :20), 38 minutes.', I(NE, HOR, 1, sp=119, core_to=LT), I(HOR, NE, 12, sp=120)), anchor='15:00')

CUR = '636'; PS = 'Polepy, škola'; TO = 'Lovečkovice, Touchořiny'
line(CUR, [UN, LS, PS, RN, NE],
 'Úštěk – Liběšice – Polepy – Vrbice – Roudnice every two hours, on the real minutes. At Polepy it meets the U32: towards Roudnice before the train to Ústí (:17), towards Úštěk after the train from Ústí (:38). '
 'The short trips Úštěk – Polepy – Liběšice run as one line with 631 Liběšice – Touchořiny: the same bus goes on in 3 minutes, and everyone changes at Liběšice. '
 'Simplified: three real buses to Roudnice start at Úštěk or Liběšice, four come back, two of them only to Liběšice; the short trips and 631 really run twice (13:25 and 15:25 from Úštěk).',
 sim('636', 120, 'Every 120, 2 buses: Úštěk, náměstí 12:51, 14:51, 16:51, 18:51, 47 minutes; Roudnice, hospital 12:14, 14:14, 16:14, 18:14 (bus station :21), 51 minutes.', I(UN, NE, '14:51', sp=121, knot='Chotiněves', core_to=RN), I(NE, UN, '14:14', sp=114, core_to=LS)),
 sim('636 + 631', 120, 'Every 120, 1 bus instead of 2 on two lines apart. As 636 Úštěk 13:25, 15:25, 17:25, 19:25 to Polepy, škola, 21 minutes; Polepy 13:47, 15:47 … to Liběšice, 13 minutes. As 631 Liběšice 14:03, 16:03 … to Touchořiny, 17 minutes; '
     'Touchořiny 14:22, 16:22 … to Lovečkovice, 3 minutes; from there empty to Úštěk. It turns at Polepy in 1 minute, as in the timetable.',
     I(UN, PS, '13:25', sp=151, notvia=[RN]), I(PS, LS, '13:47', sp=152, notvia=[RN], lay=1), I8('631', LS, TO, '14:03', sp=151), I8('631', TO, LV, '14:22', sp=154), empty(LV, UN, 14)), anchor='15:00')
CUR = '631'; line(CUR, [LS, LV, TO], 'It is on the card of 636.')

CUR = '635'
line(CUR, [UZ, 'Hoštka, náměstí', HN, 'Horní Počaply', RN],
 'Úštěk – Hoštka – Štětí – Hněvice – Horní Počaply – Bechlín – Krabčice – Roudnice every hour, on the real minutes. '
 'Simplified: the real 15:37 and 18:37 from Úštěk start only at Hoštka (16:00 and 19:00), the 19:00 ends at Hněvice, the 16:17 and the 18:17 from Roudnice end at Hoštka, and the last one runs only from Hněvice (19:43) to Drahobuz. The 13:17 also calls at Julčín (on 626). '
 'At Horní Počaply it meets 475 (Mělnicko page) from Mělník, there at :15, and to Mělník at :40; at Hněvice the R20 to Praha (:20) and from Praha (:36); at Úštěk the U11, in at :32 or :34 and out at :20 or :22.',
 sim('635', 60, 'Every 60, 3 buses: Úštěk, railway station :37, 63 minutes; Roudnice, bus station :17, 62 minutes.', I(UZ, RN, 37, sp=117), I(RN, UZ, 17, sp=114, core_to='Hoštka, náměstí')), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Úštěk
CUR = '632'; KJ = 'Úštěk, Konojedy'
line(CUR, [LV, UZ, UN, KJ],
 'Lovečkovice – Levín, Horní Vysoké – Habřina – Úštěk – Starý Týn – Konojedy every hour, on the real minutes. Every bus runs to Konojedy, where the real 13:04, 18:04 and 19:04 from Lovečkovice end at Úštěk, sídliště.',
 sim('632', 60, 'Every 60, 1 bus: Lovečkovice :04 (Úštěk :18), 24 minutes; Konojedy :30 (Úštěk :38), 22 minutes.', I(LV, KJ, 4, sp=113, core_to=UN), I(KJ, LV, 30, sp=118)), anchor='15:00')

CUR = '633'
line(CUR, [UN, 'Snědovice', RA, SC, HN],
 'Úštěk – Ostré – Robeč – Snědovice – Radouň – Čakovice – Štětí – Hněvice every two hours, on the real minutes. '
 'The real 13:10 and the 12:35 from Štětí run at other minutes. Lomy and Strachaly are served only on call towards Hněvice; no other bus goes there.',
 sim('633', 120, 'Every 120, 2 buses: Úštěk, railway station 13:04, 15:04, 17:04, 19:04, 64 minutes; Hněvice 12:48, 14:48, 16:48, 18:48, 68 minutes.', I(UZ, HN, '17:04', sp=111, knot=UN), I(HN, UZ, '14:48', sp=112, knot=SC, core_to=UN)), anchor='15:00')

CUR = '630'; LU = 'Úštěk, Lukov'
line(CUR, [UZ, LU],
 'Úštěk – Lukov, only on call in reality: in the afternoon the buses at 12:54, 14:25 and 16:21 go to Lukov and back only when somebody orders them. The only bus that runs every workday leaves at 7:19 and comes back at 7:26. No other bus goes to Lukov.',
 sim('630', 240, 'Every 240, 1 bus: Úštěk, railway station 14:25, 18:25, 7 minutes; Lukov 14:34, 18:34, 7 minutes.', I(UZ, LU, '14:25', sp=155), I(LU, UZ, '14:34', sp=156)), anchor='14:30')

# ------------------------------------------------------------------------------------------------ Štětí and Roudnice
CUR = '634'; UJ = 'Štětí, Újezd'
line(CUR, [HN, SC, 'Štětí, Brocno', UJ], 'Hněvice – Štětí – Radouň, Chcebuzská – Chcebuz – Brocno – Újezd every two hours, on the real minutes. The real 18:44 and the 19:11 back run an hour before the slot.',
 sim('634', 120, 'Every 120, 1 bus: Hněvice 13:44, 15:44, 17:44, 19:44, 25 minutes; Újezd 12:11, 14:11, 16:11, 18:11, 20 minutes.', I(HN, UJ, '13:44', sp=109), I(UJ, HN, '14:11', sp=108)), anchor='15:00')

CUR = '682'; DS, SU, DU = 'Dušníky', 'Snědovice, Sukorady', 'Dubá, autobusové nádraží'
line(CUR, [DS, NE, RN, SC, SU, DU],
 'Dušníky – Roudnice – Předonín – Račice – Štětí – Radouň – Snědovice – Sukorady every hour, on the real minutes, every second bus on through Tuhaň to Dubá. '
 'Simplified: the real buses run on to Dubá at 17:02 and 18:07 from Roudnice and come back at 12:56 and 20:36; here four a direction 12:00–20:00. The 12:02 from Roudnice ends at Štětí, the 17:11 from Dušníky at Roudnice, and the 19:45 starts at Štětí.',
 sim('682', 120, 'Every 120, 2 buses: Dušníky 13:46, 15:46, 17:46, 19:46 (Roudnice, bus station :02), 65 minutes; Sukorady 12:08, 14:08, 16:08, 18:08 (Roudnice :57), 60 minutes.',
     I(DS, SU, '13:46', sp=129, knot=RN, core_to=SC), I(SU, DS, '14:08', sp=118, core_to=RN)),
 sim('682 Dubá', 120, 'Every 120, 2 buses: Dušníky 12:46, 14:46, 16:46, 18:46 (Roudnice :02), 77 minutes; Dubá 12:56, 14:56, 16:56, 18:56 (Roudnice :57), 72 minutes.',
     I(DS, DU, '16:46', sp=135, knot=RN, core_to=SC), I(DU, DS, '12:56', sp=116)), anchor='15:00')

CUR = '683'; HB = 'Horní Beřkovice, točna'
line(CUR, [LT, 'Libotenice', RN, 'Bechlín, obecní úřad', HB],
 'Litoměřice – Terezín – České Kopisty – Libotenice – Hrobce – Roudnice – Bechlín – Horní Beřkovice every hour. '
 'Simplified: the real buses leave Litoměřice at :31 until 14:31 and at :36 from 15:36, and Horní Beřkovice at 13:07, 13:59, 15:04, 15:59 and 17:59; the 17:36 ends at Roudnice and the 17:31 starts there. Every bus goes by Předonín, really five of the eleven beyond Roudnice.',
 sim('683', 60, 'Every 60, 3 buses: Litoměřice :34 (Roudnice, bus station :26), 83 minutes; Horní Beřkovice :59 (Roudnice :33), 83 minutes.', I(LT, HB, 34, stops=cut(123, LT, 'Dobříň, rozcestí') + cut(119, 'Bechlín, Předonín, košíkárna', HB), rt=83, core_to=RN), I(HB, LT, 59, sp=126, knot=RN)), anchor='16:00')

CUR = '685'; SI, LZ, KO, ZB = 'Štětí, sídliště', 'Libochovice, železniční zastávka město', 'Budyně nad Ohří, Kostelec nad Ohří', 'Žabovřesky nad Ohří'
line(CUR, [SI, 'Hoštka', RN, 'Budyně nad Ohří, Pražská', LIB, LZ],
 'Štětí – Hoštka – Vrbice – Roudnice – Přestavlky – Budyně nad Ohří – Libochovice every hour, on the real minutes. Between Budyně and Libochovice the buses take two roads in turn: by Kostelec, and by Břežany and Žabovřesky. The bus that comes by one goes back by the other. '
 'At Libochovice, železniční zastávka město the U11 calls at :24 to Úštěk or Litoměřice and at :30 to Postoloprty. '
 'Simplified: the real 14:15 and 18:15 from Štětí go by Břežany. '
 'Three short trips have no line: Budyně 12:35 and 13:35 to Dušníky, where the 682 to Roudnice waits, and Dušníky 15:13 by Budyně and Kostelec to Mšené-lázně, Brníkov.',
 sim('685', 120, 'One line with four rows, every 120, 3 buses. Štětí, sídliště 12:15, 14:15, 16:15, 18:15 by Kostelec, 74 minutes; Libochovice, železniční zastávka 13:33, 15:33, 17:33, 19:33 back by Břežany, 69 minutes; '
     'Štětí 13:15, 15:15, 17:15, 19:15 by Břežany, 72 minutes; Libochovice 12:28, 14:28, 16:28, 18:28 back by Kostelec, 74 minutes. It turns at Libochovice in 1 minute at :27, as in the timetable.',
     I(SI, LZ, '16:15', sp=131, knot=RN, via=[KO]), I(LZ, SI, '15:33', sp=132, via=[ZB], core_to=RN), I(SI, LZ, '15:15', sp=129, knot=RN, via=[ZB]), I(LZ, SI, '14:28', sp=130, via=[KO], lay=1)), anchor='15:00')

CUR = '681'; BR, VE, CE = 'Brozany nad Ohří', 'Vědomice', 'Černěves'
line(CUR, [BR, NE, RN, VE, CE],
 'Brozany – Doksany – Nové Dvory – Roudnice – Vědomice – Černěves every hour. '
 'Simplified: the real buses leave Brozany at 12:45, 13:50, 15:10, 16:00, 17:00 and 18:00; only the first two run on to Černěves, where the 13:18 and the 14:28 start; the others turn at Vědomice (back :33, here :35). In Brozany it turns in the village; seven of the real ones start or end a minute further, at křižovatka, where 637 stops.',
 sim('681', 60, 'Every 60, 1 bus: Brozany :00, 28 minutes; Černěves :30 (Vědomice :35, Roudnice, bus station :39), 28 minutes. Two minutes to turn at both ends.', I(BR, CE, 0, sp=117, core_to=RN), I(CE, BR, 30, sp=116, knot=RN)), anchor='16:00')

CUR = '680'; RO, SV = 'Račiněves, otočka', 'Straškov-Vodochody, škola'
line(CUR, [RN, RO, SV, 'Vražkov', HB],
 'Roudnice – Přestavlky – Račiněves – Bříza – Straškov-Vodochody – Vražkov – Mnetěš – Černouček – Horní Beřkovice; back also by Ctiněves. '
 'Simplified: the real bus makes short trips between these villages (Račiněves 12:25 and 13:57 to Horní Beřkovice, back 13:20 and 14:35, Straškov 15:19 to Roudnice); here every bus runs the whole road.',
 sim('680', 120, 'Every 120, 1 bus: Roudnice, bus station 13:29, 15:29, 17:29, 19:29 (Račiněves :47), 46 minutes; Horní Beřkovice 12:35, 14:35, 16:35, 18:35, 46 minutes.',
     I(RN, HB, '13:29', stops=cut(153, RN, 'Vražkov') + cut(157, 'Mnetěš', HB), rt=46, knot=RO), I(HB, RN, '14:35', stops=cut(154, HB, RO) + cut(158, 'Račiněves', RN), rt=46, core_to=SV)), anchor='14:00')

CUR = '687'; LA = 'Louny, autobusové nádraží'; PE = 'Peruc'
line(CUR, [RN, 'Račiněves', MK, PE, LA],
 'Roudnice – Račiněves – Martiněves – Mšené-lázně – Peruc – Toužetín – Louny every hour, on the real minutes. '
 'Towards Louny the bus goes by Radešín; the other way only the real 13:23 from Mšené does, and 650 serves Radešín both ways. '
 'The real 17:58 ends at Mšené-lázně. The extra trips Mšené 13:23 – Roudnice and Roudnice 14:18 – Mšené run through to and from Lovosice: 652 + 689 + 687 on the card of 652. The 15:06 from Peruc to Louny has no slot.',
 sim('687', 60, 'Every 60, 3 buses: Roudnice, bus station :58, 67 minutes; Louny, bus station :49, 63 minutes.', I(RN, LA, 58, sp=123, core_to=MK), I(LA, RN, 49, sp=126)), anchor='16:00')

# ------------------------------------------------------------------------------------------------ Libochovice
CUR = '652'; VR = 'Vrbičany'; JE = 'Mšené-lázně, Ječovice'
line(CUR, [LO, VR, LIB],
 'Lovosice – Siřejovice – Vrbičany – Chotěšov – Libochovice, and one line that runs through to Roudnice: the bus goes on from Libochovice as 689 to Mšené-lázně and from there as 687 to Roudnice, and back the same way. '
 'The real one leaves Lovosice at 12:31 and Roudnice at 14:18. Both lines together give this road six buses each way 12:00–20:00, really six and five; the real ones are 5 minutes or less from a slot, but for the 16:01 to Vrbičany and the 15:58 from Libochovice. 689 runs from Lovosice to Libochovice by Čížkovice. Some real buses start or end at Lovosice, závod 1, which 651, 661 and the town line serve.',
 sim('652', 240, 'Every 240, two departures in each row, 1 bus: Lovosice 13:31, 14:31, 17:31, 18:31, 24 minutes; Libochovice 12:58, 13:58, 16:58, 17:58, 24 minutes. Every bus stops at Lovosice, Průmyslová, the real ones only in part.',
     I(LO, LIB, ['13:31', '14:31'], stops=cut(115, LO), rt=24, core_to=VR), I(LIB, LO, ['12:58', '13:58'], stops=cut(112, LIB, LO), rt=24)),
 sim('652 + 689 + 687', 240, 'One line, every 240, 1 bus: Lovosice 12:31, 16:31 (Libochovice 12:56, Mšené-lázně 13:23, Roudnice 13:52), 81 minutes; Roudnice 14:18, 18:18 (Mšené-lázně 14:54, Libochovice 15:21, Lovosice 15:45), 87 minutes. Only the two ends have a time.',
     I(LO, LIB, '12:31', sp=111, note='on as 689'), leg8('689', LIB, MK, sp=109, note='on at once from Libochovice', rt=27), leg8('687', MK, RN, sp=118, note='on from Mšené-lázně', rt=30),
     I8('687', RN, MK, '14:18', sp=117, note='on as 689'), leg8('689', MK, LIB, sp=114, note='on from Mšené-lázně', rt=34), leg(LIB, LO, sp=116, note='on at once from Libochovice', rt=25), window=['12:00', '20:00']), anchor='14:00')

CUR = '689'
line(CUR, [LO, 'Slatina', LIB, MK],
 'Lovosice – Čížkovice – Želechovice – Slatina – Libochovice – Mšené-lázně every two hours. Between Libochovice and Mšené-lázně the through line 652 + 689 + 687 (card 652) runs too. '
 'Simplified: the real buses are Lovosice 14:19 to Libochovice and 16:31 to Mšené; Libochovice 12:56, 15:15 and 17:01 to Mšené; Mšené 12:18 to Lovosice, 14:54 and 16:28 to Libochovice and 18:23 to Brníkov; Libochovice 15:34 to Lovosice.',
 sim('689', 120, 'Every 120, 1 bus: Lovosice 12:16, 14:16, 16:16, 18:16 (Libochovice :46), 56 minutes; Mšené-lázně 13:15, 15:15, 17:15, 19:15 (Libochovice :41), 56 minutes.', I(LO, MK, '14:16', sp=113, core_to=LIB), I(MK, LO, '15:15', stops=cut(118, MK, LIB) + cut(126, LIB, LO)[1:], rt=56, core_to=LIB)), anchor='15:00')

CUR = '637'; CB, RV, SL = 'Chotěšov, Brozanská', 'Radovesice', 'Slatina'; _637 = cut(108, LIB, CB) + cut(106, 'Vrbičany, rozcestí', LT)
line(CUR, [LT, 'Terezín, autobusové nádraží', 'Brozany nad Ohří', CB, LIB],
 'Litoměřice – Terezín – Bohušovice – Hrdly – Dolánky – Brozany – Rochov – Chotěšov – Libochovice every two hours. From Chotěšov the buses go in turn by Radovesice and by Černiv and Slatina, as the real ones do; back every bus goes by Slatina and Černiv, then in turn by Rochov, Doksany and Hrdly and by Brňany. '
 'Simplified: the real buses leave Litoměřice at 13:33 (to Rochov), 14:33 and 17:43 (by Radovesice) and 15:33 (by Slatina), and come back from Libochovice at 13:38 and 16:58 and from Rochov at 14:46. '
 'Between Litoměřice, Terezín and Brozany the 650 to Kladno (Kladensko page) runs every hour.',
 sim('637', 240, 'One line with four rows, every 240, 1 bus: Litoměřice 13:33 and 17:33 by Radovesice, 47 minutes; Litoměřice 15:33 and 19:33 by Slatina, 51 minutes; Libochovice 14:34 and 18:34 by Rochov and Doksany, 55 minutes; Libochovice 12:46 and 16:46 by Brňany, 43 minutes.',
     I(LT, LIB, '13:33', sp=109, core_to='Brozany nad Ohří', notvia=[SL]), I(LIB, LT, '14:34', rt=55, core_to='Terezín, autobusové nádraží', stops=_637, notvia=['Brňany, závod']),
     I(LT, LIB, '15:33', sp=105, core_to='Brozany nad Ohří', via=[SL]), I(LIB, LT, '16:46', sp=114, core_to='Terezín, autobusové nádraží', via=['Brňany, závod'])), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Lovosice
CUR = '651'; MZ = 'Malé Žernoseky'
line(CUR, [LT, LO, MZ],
 'Litoměřice – Mlékojedy – Lovosice – Malé Žernoseky every hour, on the real minutes. The real 12:15 starts at Lovosice, and the last one leaves Litoměřice at 19:01. Every bus stops at Lovosice, Prosmyky, where the real bus stops at 14:38 only, and towards Litoměřice only on call. '
 'By Terezín 661 runs from Litoměřice to Lovosice half an hour later.',
 sim('651', 60, 'Every 60, 1 bus: Litoměřice :31 (Lovosice, bus station :46), 25 minutes; Malé Žernoseky :58 (Lovosice :09), 25 minutes.', I(LT, MZ, 31, sp=115, core_to=LO), I(MZ, LT, 58, sp=118)), anchor='15:00')

CUR = '661'; LC, TN = 'Libčeves', 'Třebívlice, náměstí'
line(CUR, [LT, 'Terezín, autobusové nádraží', LO, TR, TN, LC],
 'Litoměřice – Terezín – Lovosice – Třebenice – Třebívlice – Libčeves every hour, on the real minutes. Every bus stops at Lovosice, Průmyslová, the real ones only between 13:00 and 14:15. The real 18:02 ends at Třebenice, Kololeč turn. Towards Lovosice every bus calls in the village of Dřemčice instead of at its turn, as the real 14:44 does; the turn is on 660. '
 'Two real trips have no slot: Lovosice 13:05 – Průmyslová and Třebívlice 14:39 straight to Lovosice.',
 sim('661', 60, 'Every 60, 3 buses: Litoměřice :02 (Lovosice, bus station :35), 68 minutes; Libčeves :44 (Lovosice :21), 67 minutes.', I(LT, LC, 2, sp=115, core_to=LO), I(LC, LT, 44, stops=cut(118, LC, TR) + cut(116, 'Třebenice, váha', LT), rt=67)), anchor='15:00')

CUR = '660'; MO, SH, BE = 'Most, 1. náměstí', 'Skršín, Chrámce', 'Bělušice, rozcestí 1.0'
line(CUR, [LO, TR, TN, LC, MO],
 'Lovosice – Třebenice – Podsedice – Třebívlice – Libčeves – Most every hour, on the real minutes. Between Kozly and Korozluky the buses take two roads in turn: by Skršín, and by Bělušice. The bus that comes by one goes back by the other. The stop Dobrčice is served only on call. '
 'Every bus stops at Sulejovice, Čížkovice and Jenčice between Lovosice and Třebenice, of the real ones only three each way; it costs no time. The real 19:05 ends at Libčeves. At Lovosice the buses come in at :49 before the R20 to Praha (:57) and to Ústí (:59) and leave after them.',
 sim('660', 120, 'One line with four rows, every 120, 3 buses. Lovosice 12:05, 14:05, 16:05, 18:05 by Skršín, 82 minutes; Most 13:29, 15:29, 17:29, 19:29 back by Bělušice, 80 minutes; Lovosice 13:05, 15:05, 17:05, 19:05 by Bělušice, 79 minutes; '
     'Most 12:26, 14:26, 16:26, 18:26 back by Skršín, 83 minutes. It turns at Most in 2 minutes, as in the timetable.',
     I(LO, MO, '14:05', sp=117, via=[SH]), I(MO, LO, '15:29', sp=132, via=[BE]), I(LO, MO, '15:05', sp=119, via=[BE]), I(MO, LO, '16:26', sp=122, via=[SH])), anchor='15:00')

CUR = '662'; KC = 'Třebenice, Kocourov'
line(CUR, [LO, TR, KC],
 'Lovosice – Třebenice – Vlastislav – Medvědice – Kocourov, three buses in the afternoon. Only the real 15:06 goes to Kocourov, on the way back only on call; the 12:31 and the 17:06 turn at Medvědice, 2 minutes before it.',
 sim('662', 480, 'Lovosice 12:31, 15:06 and 17:06, 28 minutes; Kocourov 13:01, 15:50 and 17:36, 28 minutes; 1 bus. The real 12:57 leaves Medvědice at once; the last one has no real bus back.', N(LO, KC, ['12:31', '15:06', '17:06'], sp=107, core_to='Třebenice, Medvědice'), I(KC, LO, ['13:01', '15:50', '17:36'], sp=110)))

CUR = '663'; MI, DB, VS = 'Velemín, Milešov', 'Velemín, Dobkovičky', 'Velemín, škola'
line(CUR, [LO, VS, MI, DB],
 'Lovosice – Vchynice – Velemín – Milešov every hour, and Lovosice – Boreč – Sutom – Velemín – Chotiměř – Dobkovičky every two hours. '
 'Simplified: the real buses by Sutom leave Lovosice at 12:29, 14:32, 16:32 and 18:32 (the last to Milešov) and Dobkovičky at 13:06, 15:48 and 17:19. Sutom is served only on call. '
 'The real 14:28 from Milešov also calls at Opárno, which is on 097. On workdays no bus runs on to Žalany. The Milešov bus comes in at Lovosice at :53, before the R20 to Praha (:57) and to Ústí (:59), and leaves after them.',
 sim('663', 60, 'Every 60, 1 bus: Lovosice :02, 24 minutes; Milešov :28, 25 minutes.', I(LO, MI, 2, sp=115, notvia=['Velemín, Březno']), I(MI, LO, 28, sp=124)),
 sim('663 Dobkovičky', 120, 'Every 120, 1 bus: Lovosice 12:32, 14:32, 16:32, 18:32, 37 minutes; Dobkovičky 13:49, 15:49, 17:49, 19:49, 33 minutes, half an hour from the Milešov bus.', I(LO, DB, '14:32', sp=125, core_to=VS, via=['Velemín, Březno']), I(DB, LO, '15:49', sp=130)), anchor='15:00')

CUR = '664'; SS = 'Třebívlice, Skalice'
line(CUR, [LO, 'Třebenice, váha', 'Klapý', TN, SS],
 'Lovosice – Třebenice – Klapý – Lkáň – Solany – Třebívlice – Staré – Skalice every two hours, on the real minutes. The real 12:35 runs half an hour before the slot. The 13:57 to Třebívlice has no slot, so Sedlec, Lkáň and Solany have four buses from Lovosice, really five. The evening ones go by Čížkovice and Želechovice (on 689).',
 sim('664', 120, 'Every 120, 1 bus: Lovosice 13:05, 15:05, 17:05, 19:05, 52 minutes; Skalice 13:59, 15:59, 17:59, 19:59, 50 minutes.', I(LO, SS, '15:05', sp=107, core_to=TN), I(SS, LO, '15:59', sp=112)), anchor='15:00')

CUR = '665'; HO = 'Evaň, Horka'
line(CUR, [LO, 'Klapý', LIB, HO],
 'Lovosice – Třebenice – Klapý – Libochovice – Evaň every two hours, on the real minutes. The real 12:15 leaves 10 minutes later and the 13:20 back 15 minutes later. From Evaň, Horka the bus is only on call in reality. In the afternoon no bus runs on to Peruc.',
 sim('665', 120, 'Every 120, 1 bus: Lovosice 12:05, 14:05, 16:05, 18:05, 44 minutes; Evaň, Horka 13:05, 15:05, 17:05, 19:05, 44 minutes.', I(LO, HO, '14:05', sp=113, core_to='Evaň'), I(HO, LO, '15:05', sp=112, knot='Evaň')), anchor='15:00')

CUR = '666'; CM = 'Čížkovice, cementárna'
line(CUR, [LO, CM], 'The shift bus to the cement works at Čížkovice: 5:30 and 13:30 there, 6:05 and 14:05 back.',
 sim('666', 480, 'Lovosice 13:30 (in the game also 5:30 and 21:30), 11 minutes; cement works 14:05, 11 minutes; 1 bus.', N(LO, CM, '13:30', sp=103), N(CM, LO, '14:05', sp=104)))

CUR = '706'; SE = 'Děčany, Semeč'
line(CUR, [TN, SE], 'Třebívlice – Semeč, one round trip in the afternoon and one in the morning (7:42); no other bus goes to Semeč. At Třebívlice the 703 to Louny (Lounsko · Chomutovsko page) leaves at 14:39.',
 sim('706', 480, 'Třebívlice 14:30, 3 minutes; Semeč 14:34, 3 minutes; 1 bus, which turns at Semeč in 1 minute, as in the timetable.', N(TN, SE, '14:30', sp=143), N(SE, TN, '14:34', sp=142, lay=1)))

CUR = '097'; RD = 'Řehlovice, Radejčín'
line(CUR, [LO, 'Velemín', RD],
 'Lovosice – Opárno – Velemín – Chotiměř – Kletečná – Radejčín every two hours, on the real minutes. It is the bus part of the train line U6 Lovosice – Teplice: there are no trains between Lovosice and Radejčín until 11 December 2027. At Radejčín the train to Teplice leaves 4 minutes after the bus comes in (:32), and the train from Teplice is there 5 minutes before the bus leaves (:22). At Lovosice the R20 to Praha (:57) and to Ústí (:59) stand between its arrival at :52 and its departure at :03.',
 sim('097', 120, 'Every 120, 1 bus: Lovosice 12:03, 14:03, 16:03, 18:03, 25 minutes; Radejčín 13:27, 15:27, 17:27, 19:27, 25 minutes.', I(LO, RD, '14:03', sp=11), I(RD, LO, '15:27', sp=10)), anchor='15:00')

# ------------------------------------------------------------------------------------------------ coach
CUR = '385'; PH, BP = 'Praha, Nádraží Holešovice', 'Budyně nad Ohří, Pražská'
line(CUR, [LIB, BP, RN, PH],
 'Libochovice – Budyně nad Ohří – Roudnice – Praha for commuters: the real coaches go to Praha at 5:15, 6:00 and 7:00 and come back at 15:00, 16:00, 17:00 and 18:30. '
 'Simplified: every two hours both ways, so that a coach is back in time. The real 15:00 ends at Roudnice, Podlusky, the 16:00 and the 18:30 at Budyně, and two of the three morning ones start there; here every coach runs to Libochovice.',
 sim('385', 120, 'Every 120, 2 coaches: Praha, Nádraží Holešovice 13:00, 15:00, 17:00, 19:00, 65 minutes; Libochovice 13:05, 15:05, 17:05, 19:05 (in the morning 5:05, Budyně 5:15), 65 minutes.', I(PH, LIB, '17:00', sp=2, core_to=RN), I(LIB, PH, '5:05', sp=1, knot=BP)), anchor='16:00')

CUR = '423'; PQ = 'Praha, Prosek'
line(CUR, [PQ, MK], 'One bus each way on school days, straight between Praha and Mšené-lázně: at 7:20 from Praha and at 13:30 back.',
 sim('423', 480, 'Praha, Prosek 7:20 (in the game also 15:20 and 23:20), 40 minutes; Mšené-lázně 13:30, 40 minutes; 1 bus.', N(PQ, MK, '7:20', sp=1001), N(MK, PQ, '13:30', sp=1002)))

# ------------------------------------------------------------------------------------------------ not modelled, coverage, checks, network
UNMODELLED = {
 '650': 'The whole line Litoměřice – Terezín – Budyně nad Ohří – Mšené-lázně – Slaný – Kladno is on the Kladensko page: every 60, 5 buses, from Litoměřice, horní nádraží :46 (bus station :54) and from Kladno :10 (Litoměřice, bus station :05). '
        'Only its evening buses run 5 minutes on to Pokratice (there at 19:14 and 20:14, from there at 19:42); A, B, C and D serve Pokratice.'}
COVEX = {
 'Libochovice, škola': 'One school trip of 637 (13:36) and one of 665 (12:44). The bus station and the railway stop are on 637, 652, 665, 685 and 689.',
 'Budyně nad Ohří, Písty': 'The short trips of 685 between Budyně and Dušníky (12:35, 13:35, 15:13); 650 (Kladensko page) stops there every hour.',
 'Roudnice nad Labem, Hornická': 'One short trip of the town line (13:05); 467 to Mělník and Mladá Boleslav (Mladoboleslavsko page) stops there every hour.',
 **{x: 'Two trips of 687 each way between the bus station and the railway station in Louny (13:05 and 14:05, back 13:42 and 14:42); the town buses of Louny are on the Lounsko · Chomutovsko page.' for x in ('Louny, Praga', 'Louny, železniční stanice')}}
OWNER = [
 ['557540', 'A every 60 and A Timo with its four real trips, 2 buses. The real 12:20, 13:20 and the Timo trips are exact, the other four 10 to 30 minutes from a slot.', 'the ten real departures, every 480: they need two lines (8 in a row at most), 2 buses too.'],
 ['557550', 'B every 45, 1 bus. The real 12:00, 14:15, 16:30, 17:15 and 19:30 are exact, the others 10 to 20 minutes from a slot.', 'the 11 real departures, every 480, in two lines: 2 buses.'],
 ['557570', 'D every 45, 1 bus. The real 12:20, 16:05 and 17:35 are exact, the others 5 to 20 minutes from a slot.', 'the ten real departures, every 480, in two lines: 2 buses.'],
 ['558001', 'MHD Lovosice every 60, 1 bus. The real buses are 5 minutes or less from a slot, the 13:45 back 10. Every bus runs by Purkyňova and to závod 2, where the real ones go in part, so it has 5 and 9 minutes to turn.', 'the real departures, every 480: 1 bus too, 11 values, on several roads.'],
 ['639', 'MHD Štětí at the real minutes, 1 bus. Of the six real :42 from Hněvice one goes by Stračí (13:42), two by Okružní (15:42, 17:42) and three straight; here all go by Stračí. Back every :58 goes by Okružní, really only the 15:58 and the 17:58.', 'the :14 by Okružní too: 1 bus as well, but no bus from Hněvice to prádelna on this line. Every bus on its real road: three lines, 3 buses.'],
 ['557560', 'C every 60, 1 bus. All six real buses are exact; it also runs at 12:00 and 19:00, where no real bus does.', 'the six real departures, every 480: 1 bus too, six values instead of one.'],
 ['686', 'MHD Roudnice nad Labem every 60, 1 bus, at the real minutes. The short 13:04 from ČSAD to Žižkova has no slot, the 13:13 really goes by Čihadla, the 17:13 ends at the railway station and the 17:56 starts there.', 'a line of its own for the 13:04: 1 bus more.'],
 ['621', '621 every 60, 1 bus, at the real minutes. The real 12:06 starts in the town, the 17:29 and the 19:34 end there, and the 18:11 back goes from the town by Žalhostice.', 'the real ends, every 480: 16 values instead of two.'],
 ['626', '626 every 60, 2 buses, all nine real buses exact. No real bus runs at 12:10, 18:10 and 19:10 from Litoměřice and at 13:05, 17:05, 18:05 and 19:05 from Radouň.', 'every 90: 2 buses too, but more than half of the real minutes are lost.'],
 ['632', '632 every 60, 1 bus, at the real minutes; Konojedy has eight buses each way, where five really go.', 'the real ends, every 480: two lines, 2 buses.'],
 ['635', '635 every 60, 3 buses, at the real minutes, every bus on the whole road. Five of the 15 real ones are shorter: from Hoštka 16:00 and 19:00 (to Hněvice), to Hoštka 16:17 and 18:17, and 19:43 Hněvice – Drahobuz.', 'the real ends, every 480: 15 departures between four pairs of ends.'],
 ['620', '620 with the real departures from Litoměřice, 1 bus, all on the long road by Mentaurov and Lbín. The real 13:50 goes straight, so its way back leaves at 14:20 instead of 14:11; the last one leaves Tlučeň at 17:55, the real one Hlinná at 17:49.', 'the 13:50 and the 17:25 as lines of their own: 2 buses more.'],
 ['623', '623 at the real minutes, in turn by Myštice and by Těchobuzice, 2 buses. Seven of the 15 real buses go by the other road than here (13:59, 16:59, 17:59 and 18:59 from Bohušovice; 12:03, 15:03 and 16:03 from Lovečkovice). Each road has as many buses as really, some of them an hour earlier or later.', 'every bus at its real road, every 480: 3 buses and four rows with up to four departures each.'],
 ['624', '624 every 60 to Liběšice, 629 every 60 to Kamýk, together 2 buses, at the real minutes. The real 19:19 from Býčkovice is 30 minutes from a slot.', 'the two lines apart: 3 buses.'],
 ['627', '627 every 120, 1 bus. The real 13:28 out and the 15:01 back are 2 minutes or less from a slot, the 12:33 10, the others 20 to 50. No bus runs straight to Dolní Nezly any more.', 'the real trips, every 480: three lines, 3 buses.'],
 ['628', '628 every 80, 1 bus. The real 13:09, 13:48, 14:24 and 15:03 are 7 minutes or less from a slot, the 15:34 15, the 16:34 and the 15:59 back 35 to 40.', 'the real departures, every 480: two lines, 2 buses.'],
 ['630', '630 every 240, 1 bus, for Lukov: two buses each way 12:00–20:00 where really three run on call.', 'no line at all, and Lukov without a bus.'],
 ['633', '633 every 120, 2 buses. The real 14:48 and 16:48 and the 15:06 and 17:04 fit, the 13:10 is 6 minutes, the 12:35 20 and the 19:48 60 minutes from a slot.', 'the real departures, every 480: three lines, 3 buses.'],
 ['634', '634 every 120, 1 bus. The real 18:44 out and the 19:11 back have a slot an hour later.', 'the four real departures each way, every 480: 1 bus too.'],
 ['636', '636 every 120, 2 buses, and 636 + 631 every 120, 1 bus. All real buses are 7 minutes or less from a slot. 636 + 631 also runs at 17:25 and 19:25 from Úštěk, where no real bus does.', '636 + 631 every 480 with two departures a row: 1 bus too, eight values instead of four.'],
 ['637', '637 with a bus every two hours, 1 bus. The real 13:33 and 15:33 are exact, the 17:43 is 10 minutes, the 16:58 back 12 and the 14:33 and the 13:38 back about an hour from a slot.', 'the real departures, every 480: four roads, 3 buses.'],
 ['651', '651 every 60, 1 bus, at the real minutes. The 12:15 from Lovosice and the 19:01 from Litoměřice are 30 minutes from a slot.', 'the real departures, every 480: 2 buses.'],
 ['652', '652 every 240 with two departures in each row, 1 bus, and the through line 652 + 689 + 687 every 240, 1 bus. The through line really runs once each way in the afternoon (12:31 and 14:18); here also 16:31 from Lovosice, which is the real 16:31 to Libochovice and 17:01 to Mšené, and 18:18 from Roudnice, which has no real bus.', 'no through line and 652 every 60: 1 bus fewer, but everyone changes at Libochovice and Mšené-lázně, and the extra buses of 687 (Mšené 13:23, Roudnice 14:18) have no slot.'],
 ['660', '660 every 120 on each road, 3 buses, at the real minutes. The 18:26 from Most goes by Skršín and the 19:29 by Bělušice, the real ones the other way round. From Lovosice the 18:05 goes by Skršín, really by Bělušice, and the 19:05 to Most really ends at Libčeves.', 'the real roads, every 480: 4 buses.'],
 ['661', '661 every 60, 3 buses, at the real minutes. The short 13:05 Lovosice – Průmyslová and the 14:39 Třebívlice – Lovosice have no slot; the next buses leave Lovosice at 13:31 (652) and Třebívlice at 14:54. Towards Lovosice every bus goes by the village of Dřemčice, really only the 14:44.', '664 + 661 with the real 13:57 and 14:39, every 480: 1 bus more; a line of its own for the 13:05: 1 bus more.'],
 ['662', '662 with the real departures from Lovosice, 1 bus, all to Kocourov. The 12:57 back leaves at 13:01, and the 17:36 back has no real bus.', 'the 12:31 and the 17:06 only to Medvědice: 1 bus more.'],
 ['663', '663 every 60, 1 bus, exact, and 663 Dobkovičky every 120, 1 bus: from Lovosice 3 minutes or less from the real buses, from Dobkovičky 43, 1 and 30 minutes. The 18:32 really runs to Milešov.', 'Dobkovičky with the real departures, every 480: 1 bus too, six values instead of two, and turns of 0 minutes at 13:06.'],
 ['664', '664 every 120, 1 bus. The 15:05, 17:05 and 19:05 and the buses back are exact, the 12:35 is 30 minutes from a slot. The 13:57 to Třebívlice has none: at Sedlec and Lkáň the next slots are about 50 minutes away. The last one back (19:59) really ends at Třebívlice.', '664 + 661 with the real 13:57 and 14:39, every 480: 1 bus more.'],
 ['665', '665 every 120, 1 bus. Six of the eight real buses are exact, the 12:15 is 10 and the 13:20 back 15 minutes from a slot.', 'the real departures, every 480: 1 bus too, eight values instead of two.'],
 ['680', '680 every 120 on the whole road, 1 bus. The real 14:35 is exact, the 13:57 from Račiněves is 10 minutes from a slot, the 12:25 38, the 15:19 from Straškov 18, the 13:20 45 and the 12:05 from Vražkov 52.', 'the real short trips, every 480: seven trips between six pairs of ends, three lines, 2 or 3 buses.'],
 ['681', '681 every 60 to Černěves, 1 bus with 2 minutes at both ends. The 16:00, 17:00 and 18:00 are exact, the earlier ones 10 to 15 minutes from a slot; the buses back are 2 minutes off, but for the 13:18 (12) and the 12:11 from Roudnice (28).', 'every 60 only to Vědomice, back :33, with 10 minutes to turn: 1 bus too, but no bus at Černěves.'],
 ['682', '682 and 682 Dubá every 120 in turn, 4 buses, at the real minutes. The 18:07 to Dubá runs an hour before or after a slot of 682 Dubá, and Dubá has four buses each way where really two go and one comes.', '682 every 60 to Sukorady (3 buses) and Dubá 17:02, 18:07 out and 12:56 back, every 480: 5 buses in all.'],
 ['683', '683 every 60, 3 buses. The real buses are 3 minutes or less from a slot, two at Horní Beřkovice 5 and 8. Every bus goes by Předonín, 2 minutes longer, the real ones in part.', 'the real departures, every 480: 4 buses.'],
 ['684', '684 every 60, 2 buses, exact but for the extra 14:42 from Litoměřice by Polepy, which has no slot.', 'a line of its own for the 14:42 with an empty run back: 1 bus more.'],
 ['685', '685 in turn on the two roads, 3 buses, at the real minutes. The short trips between Budyně and Dušníky (12:35, 13:35, and 15:13 on to Brníkov) have no slot.', 'a line of its own Budyně – Dušníky, every 480: 1 bus more.'],
 ['687', '687 every 60, 3 buses, at the real minutes. The 15:06 Peruc – Louny has no slot; the next bus leaves Peruc at 15:41.', 'a line of its own: 1 bus more.'],
 ['689', '689 every 120, 1 bus. The real 14:19 from Lovosice is 3 minutes from a slot, the 16:31 to Mšené-lázně 15, the 15:34 from Libochovice 7, the 12:18 and the 16:28 from Mšené about 50.', 'the real departures, every 480: 2 buses.'],
 ['385', '385 every 120 both ways, 2 coaches. The real 15:00 and 17:00 are exact, the 18:30 is 30 and the 16:00 60 minutes from a slot. Of the morning coaches the 5:15 is exact, the 7:00 15 minutes and the 6:00 an hour off.', 'the real departures, every 480: 4 coaches, one of which goes back empty.']]
NETWORK = [
 ['in', 'Roudnice nad Labem until 28 February 2027', 'Towards the town 682 and 683 stop at Dobrovského instead of Bezděkov škola, and the town line leaves Bezděkov škola out. The regular timetable, valid again from 1 March, is typed; its minutes are the same.'],
 ['in', '620 by Lbín', 'The detour runs until the end of the timetable year, 11 December 2027.'],
 ['in', '097 (U6) instead of trains Lovosice – Radejčín', 'All year, until 11 December 2027.'],
 ['out', 'MHD Litoměřice E (bus station – swimming pool)', 'It runs only in July and August.'],
 ['out', '413 Litoměřice – Praha, Letňany', 'On the Mělnicko page: from Litoměřice :15.'],
 ['out', '369 Štětí – Praha, Ládví', 'On the Mělnicko page: from Štětí, závod :56.'],
 ['out', '467 Roudnice – Mělník – Mladá Boleslav', 'On the Mladoboleslavsko page: from Roudnice, u hřbitova :45.'],
 ['out', '617 Roudnice – Slaný – Kladno', 'On the Kladensko page: from Roudnice, railway station :21.'],
 ['out', '506 Lovosice – Bílina', 'On weekends only; on workdays it ends at Kostomlaty pod Milešovkou (Teplicko · Mostecko page).']]

# ================================================================================================ END OF LINES
c['lines'] = LINES
c['unmodelled'], c['coverage_exceptions'], c['owner_checks'], c['network_state'] = UNMODELLED, COVEX, OWNER, NETWORK
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

"""Every line of the 15 Dec 2026 state (Frýdek-Místek, Třinec, Frýdecko · Těšínsko), as redesigned on 22 Dec 2026 under today's rules:
plain cards of two rows, the interval the real trips keep first, else every 480 with the real departures, real ends, every real trip of
12:00-20:00 typed or named. None of these lines is built in the game. Read by new_state_2026_12_15.py; the reasons per line are in
../method-check-2026-12-22.md.

A row is (from, to, times[, options]). Stop names are given by their end ('Marlenka') and looked up among the stops of the line's own trips.
Times: 'H:MM' departures at `from`; for a plain interval one of them is enough. options: k = the core point a trip must pass instead of `to`
(trips that end short of it), knot = the times are those at this stop, lines = other line numbers whose trips the row runs ('340+351' = joined trips, "bez přestupu" in the
timetable), untimed = empty run back (rt minutes), via / notvia / stops_via / rt / lay as in odis-regional-hko/scripts/05_schedule.py."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ST = os.path.join(os.path.dirname(HERE), 'states', '2026-12-15')
LINES = {}; STOPN = {}; TRIPS = {}

def init(nm, alias):
    """stop names of every line (after 02_timetable), as the pipeline writes them"""
    T = json.load(open(os.path.join(ST, 'data', 'derived', 'trips.json'), encoding='utf-8'))
    T.update(json.load(open(os.path.join(ST, 'data', 'derived', 'through_trips.json'), encoding='utf-8')))
    for L, tr in T.items():
        TRIPS[L] = [([alias.get(nm(x), nm(x)) for x in t['stops']], t['times']) for t in tr]
        STOPN[L] = {z for st, _ in TRIPS[L] for z in st}
def road(lines, fr, to, at):
    """the stops and running time of the trip that leaves `fr` at `at` (option road): for a loop past both stands of the Třinec bus station"""
    m = int(at.split(':')[0]) * 60 + int(at.split(':')[1])
    for l in lines:
        for st, tm in TRIPS.get(l, []):
            for i, z in enumerate(st):
                if z == fr and tm[i] == m and to in st[i + 1:]:
                    j = len(st) - 1 - st[::-1].index(to); o = []
                    for z2 in st[i:j + 1]:
                        if not o or o[-1] != z2: o.append(z2)
                    return o, tm[j] - m
    raise KeyError((lines, fr, to, at))
def stop(L, q):
    """the stop called q among the stops of these lines, in this order: the row's own numbers, the numbers in the line's name"""
    for l in [x for l in L for x in re.findall(r'\d{3}', l)]:
        s = STOPN.get(l, ())
        c = [x for x in s if x == q] or [x for x in s if x.endswith(', ' + q)] or [x for x in s if x.lower().endswith(q.lower())]
        if c: return min(c, key=lambda x: (len(x), x))
    raise KeyError((L, q))

def line(L, *sims, **kw): LINES[L] = dict(core=[], sim=list(sims), note='', **kw)
def sim(L, name, every, *rows, **kw):
    legs = []
    for r in rows:
        a, b, at = r[:3]; o = dict(r[3]) if len(r) > 3 else {}
        look = o.get('lines', [L]) + [L, name]
        g = dict(fr=stop(look, a), to=stop(look, b))
        if at == 'empty': o.pop('lines', None)          # an empty run has no number; `lines` only helps to find its stops
        if 'lines' in o: g['lines'] = o.pop('lines')
        if 'k' in o: g['core_to'] = stop(look, o.pop('k'))
        for v in ('via', 'notvia', 'stops_via'):
            if v in o: g[v] = [stop(look, x) for x in o.pop(v)]
        if at == 'empty': g.update(untimed=True, stops=[g['fr'], g['to']])
        elif 'knot' in o: g['knot'] = stop(look, o.pop('knot')); g['knot_at'] = at.split()
        else: g['at'] = at.split()
        if 'road' in o: g['stops'], g['rt'] = road(g.get('lines', [L]), g['fr'], g['to'], o['road'])
        if 'parts' in o:                        # a road put together from two trips: (line, from, to, departure) each
            o['parts'] = [[l, stop([l], a), stop([l], b), t] for l, a, b, t in o['parts']]
            q = [road([l], a, b, t) for l, a, b, t in o['parts']]
            g['stops'] = q[0][0] + [z for r, _ in q[1:] for z in r[1:]]; g['rt'] = o.pop('rt', None) or sum(m for _, m in q)
        g.update(o); legs.append(g)
    s = dict(name=name, every=every, legs=legs, window=kw.pop('window', ['12:00', '20:00'] if every >= 240 else None), **kw)
    if s['window'] is None: s.pop('window')
    return s

def build():
    L = '301'
    line(L, sim(L, '301', 30, ('Riviéra', 'Marlenka', '12:03'), ('Marlenka', 'Riviéra', '12:13', dict(notvia=['Pavlíkova točna']))),
         sim(L, '301 Pavlíkova', 30, ('Pavlíkova točna', 'Marlenka', '12:07'), ('Marlenka', 'Pavlíkova točna', '12:03')),
         sim(L, '301 Řepiště', 480, ('Marlenka', 'U kříže', '14:08 15:08 16:08 16:43 17:38'), ('U kříže', 'Marlenka', '14:17 15:17 16:17 16:52 17:47')))
    L = '302'
    line(L, sim(L, '302', 30, ('Frýdecká skládka', 'Letná, točna', '12:08'), ('Letná, točna', 'Frýdecká skládka', '12:28')),
         sim(L, '302 Tesco', 480, ('Myslivečka', 'Tesco', '13:41 14:11 14:41 18:11 18:51 19:12 19:51'), ('Tesco', 'Myslivečka', '13:55 14:25 14:55 18:25 19:05 19:25 20:06'), window=['12:00', '20:10']))
    L = '303'
    line(L, sim(L, '303', 60, ('VÚHŽ parkoviště', 'Obecní úřad', '12:31'), ('Obecní úřad', 'VÚHŽ parkoviště', '12:35')),
         sim(L, '303 Hodoňovice', 60, ('Dobrovského', 'Kamenec', '12:05'), ('Kamenec', 'Dobrovského', '12:00')))
    L = '304'
    line(L, sim(L, '304', 60, ('železniční stanice', 'garáž ČSAD', '12:32'), ('garáž ČSAD', 'železniční stanice', '12:35', dict(stops_via=['Měrkovice, transformátor']))))
    L = '305'
    line(L, sim(L, '305', 60, ('Frýdek, železniční stanice', 'Horní Sklenov, restaurace', '12:13'), ('Horní Sklenov, restaurace', 'Frýdek, železniční stanice', '12:59')))
    L = '306'
    line(L, sim(L, '306', 30, ('poliklinika', 'železniční stanice', '12:00'), ('železniční stanice', 'poliklinika', '12:03')))
    L = '307'
    line(L, sim(L, '307', 30, ('železniční stanice', 'poliklinika', '12:16'), ('poliklinika', 'železniční stanice', '12:03')))
    L = '308'
    line(L, sim(L, '308 Záhoří', 60, ('poliklinika', 'Skalice, Záhoří', '12:28'), ('Skalice, Záhoří', 'poliklinika', '12:57')),
         sim(L, '308 Mitrovice', 480, ('poliklinika', 'Mitrovice', '13:19 15:04 17:19', dict(k='Folvark')), ('Mitrovice', 'poliklinika', '14:01 15:34 18:01')))
    L = '309'; line(L, sim(L, '309', 30, ('poliklinika', 'poliklinika', '12:15')))
    L = '310'; line(L, sim(L, '310', 30, ('poliklinika', 'poliklinika', '12:00')))
    L = '311'
    line(L, sim(L, '311', 30, ('Riviéra', 'U kříže', '12:23'), ('U kříže', 'Riviéra', '12:12')))
    L = '312'
    line(L, sim(L, '312', 30, ('železniční stanice', 'Brušperk, točna', '12:05', dict(stops_via=['Chamrád'])), ('Brušperk, točna', 'železniční stanice', '12:17', dict(stops_via=['Chamrád']))))
    L = '313'
    line(L, sim(L, '313', 480, ('Frýdek, železniční stanice', 'Nošovice, střed', '13:31 16:45', dict(notvia=['Hutní montáže'])), ('Nošovice, střed', 'Frýdek, železniční stanice', '14:10 17:07', dict(notvia=['Hutní montáže']))),
         sim(L, '313 Sviadnov', 480, ('Frýdek, železniční stanice', 'Hutní montáže', '12:38', dict(lines=['313+313'])), ('Hutní montáže', 'Frýdek, železniční stanice', '14:23', dict(lines=['313+313']))))
    L = '314'
    line(L, sim(L, '314', 60, ('Revoluční', 'Janovice, konečná', '12:21'), ('Janovice, konečná', 'Revoluční', '12:40', dict(road='12:40'))))
    L = '316'
    line(L, sim(L, '316', 480, ('poliklinika', 'Palkovice, centrum', '12:53 13:53 15:43', dict(lines=['315'])), ('Palkovice, centrum', 'poliklinika', '13:18 14:18 16:08')))
    L = '318'
    line(L, sim(L, '318', 60, ('poliklinika', 'hotel Visalaje', '12:58'), ('hotel Visalaje', 'poliklinika', '12:57')))
    # --- Frýdlantsko
    L = '340'
    line(L, sim(L, '340 + 351', 480, ('Frýdlant n.Ost., železniční stanice', 'Náměstí Republiky', '12:06'), ('Náměstí Republiky', 'Lipové', '14:15', dict(lines=['340+351'])),
                ('Lipové', 'Frýdlant n.Ost., železniční stanice', 'empty', dict(lines=['340+351'], rt=30))),
         sim(L, '340', 480, ('Místek, Anenská', 'Frýdlant n.Ost., železniční stanice', '13:03 14:20', dict(notvia=['Náměstí Republiky'])), ('Frýdlant n.Ost., železniční stanice', 'Místek, Anenská', '14:26 15:06', dict(notvia=['Náměstí Republiky']))))
    L = '341'
    line(L, sim(L, '341 + 346', 90, ('Frýdlant n.Ost., železniční stanice', 'Janovice, konečná', '12:04'),
                ('Janovice, konečná', 'Frýdlant n.Ost., železniční stanice', '12:30', dict(lines=['341+346', '341'], rt=48, parts=[('341', 'Janovice, konečná', 'Frýdlant n.Ost., zahradnictví', '12:30'), ('346', 'Frýdlant n.Ost., zahradnictví', 'Frýdlant n.Ost., železniční stanice', '12:47')]))))
    L = '342'
    line(L, sim(L, '342', 480, ('železniční stanice', 'Kozlovice, střed', '12:20 14:45 16:25'), ('Kozlovice, střed', 'železniční stanice', '13:44 15:19 16:49')))
    L = '343'
    line(L, sim(L, '343', 60, ('Frýdlant n.Ost., železniční stanice', 'Plucnarka', '12:48', dict(k='restaurace Kněhyně')), ('Plucnarka', 'Frýdlant n.Ost., železniční stanice', '13:07', dict(k='Čeladná, železniční stanice'))))
    L = '344'
    line(L, sim(L, '344', 60, ('Frýdlant n.Ost., železniční stanice', 'Raškovice, škola', '12:05'), ('Raškovice, škola', 'Frýdlant n.Ost., železniční stanice', '12:04', dict(road='12:16'))),
         sim(L, '344 Hyundai', 480, ('Frýdlant n.Ost., železniční stanice', 'hlavní brána', '12:35'), ('hlavní brána', 'Frýdlant n.Ost., železniční stanice', '14:25')))
    L = '345'
    line(L, sim(L, '345', 80, ('železniční stanice', 'parkoviště', '13:15'), ('parkoviště', 'železniční stanice', '12:15')))
    L = '346'
    line(L, sim(L, '346 Paseky', 480, ('železniční stanice', 'železniční stanice', '13:50 15:24', dict(road='13:50'))))
    L = '347'
    line(L, sim(L, '347', 60, ('železniční stanice', 'Palkovice, transformátor', '12:30', dict(k='Tomis parkoviště')), ('Palkovice, transformátor', 'železniční stanice', '12:57')))
    L = '348'
    line(L, sim(L, '348 + 349', 60, ('Frýdlant n.Ost., železniční stanice', 'Bílá, Konečná, st.hr.', '12:53', dict(lines=['348+349'], stops_via=['Stýskalonka'], rt=57)),
                ('Bílá, Konečná, st.hr.', 'Frýdlant n.Ost., železniční stanice', '12:52', dict(lines=['349+348'], k='Ostravice, autobusová stanice', rt=56,
                 parts=[('349', 'Bílá, Konečná, st.hr.', 'Bílá, zámeček', '15:50'), ('348', 'Bílá, zámeček', 'Frýdlant n.Ost., železniční stanice', '15:16')]))))
    # --- Frýdecko
    L = '351'
    line(L, sim(L, '351', 60, ('Náměstí Republiky', 'Bebek', '12:43', dict(k='Lipové', road='14:43')), ('Bebek', 'Náměstí Republiky', '12:12')),
         sim(L, '351 Frýdek', 480, ('Náměstí Republiky', 'Frýdek, autobusové nádraží', '14:15 16:13 18:15', dict(notvia=['Lipové'], road='14:15')), ('Frýdek, autobusové nádraží', 'Náměstí Republiky', '13:11 15:31 17:00', dict(notvia=['Lipové'], road='13:11'))),
         sim(L, '351 Místek', 480, ('Místek, Anenská', 'Lipové', '12:34 15:44 17:49', dict(notvia=['Bebek', 'Náměstí Republiky'], road='12:34')), ('Lipové', 'Místek, Anenská', '13:55 16:40 18:45', dict(notvia=['Bebek', 'Náměstí Republiky']))))
    L = '352'
    line(L, sim(L, '352', 480, ('Náměstí Republiky', 'Frýdek, autobusové nádraží', '17:27 18:17', dict(k='Revoluční')), ('Frýdek, autobusové nádraží', 'Náměstí Republiky', '13:28 15:38')))
    L = '354'
    line(L, sim(L, '354', 480, ('Frýdek, autobusové nádraží', 'Náměstí Republiky', '14:05'), ('Náměstí Republiky', 'Frýdek, autobusové nádraží', '13:00')))
    L = '355'
    line(L, sim(L, '355', 480, ('Frýdek, autobusové nádraží', 'Airport nádraží', '12:44'), ('Airport nádraží', 'Frýdek, autobusové nádraží', '14:15')))
    L = '357'
    line(L, sim(L, '357 + 358', 480, ('Frýdek, autobusové nádraží', 'křižovatka k Dobraticím', '14:25 16:35'), ('křižovatka k Dobraticím', 'Frýdek, autobusové nádraží', '13:25 14:32', dict(lines=['357+358', '357']))),
         sim(L, '357 Raškovice', 120, ('hotel Ondráš', 'křižovatka k Dobraticím', '12:00'), ('křižovatka k Dobraticím', 'hotel Ondráš', '13:27')))
    L = '358'
    line(L, sim(L, '358', 480, ('Krytý bazén', 'hlavní brána', '12:58', dict(notvia=['Hyundai Steel'])), ('hlavní brána', 'Krytý bazén', '14:18', dict(notvia=['Hyundai Steel']))),
         sim(L, '358 Steel', 480, ('Riviéra', 'Hyundai Steel', '12:53'), ('PZ IZS', 'Riviéra', '14:17')),
         sim(L, '358 Frýdek', 480, ('Frýdek, autobusové nádraží', 'Hyundai Steel', '13:57 17:57'), ('Hyundai Steel', 'Frýdek, autobusové nádraží', '15:57 19:28')))
    HR = 'Ostrava, Hranečník'
    L = '383'
    line(L, sim(L, '383', 80, (HR, 'Řepiště, u kříže', '12:48'), ('Řepiště, u kříže', HR, '13:07', dict(road='15:47'))),
         sim(L, '383 + 387', 480, (HR, 'Lučina, přehrada', '18:33', dict(lines=['383+387'])), ('Lučina, přehrada', HR, '20:22', dict(lines=['387+383']))))
    L = '385'
    line(L, sim(L, '385', 480, ('Náměstí Republiky', 'hlavní brána', '12:54 12:55'), ('hlavní brána', 'Náměstí Republiky', '14:15 14:20')))
    L = '386'
    line(L, sim(L, '386', 480, ('Svinov, mosty', 'hlavní brána', '12:40 12:42'), ('hlavní brána', 'Svinov, mosty', '14:19 14:23')))
    L = '387'
    line(L, sim(L, '387', 480, (HR, 'Na husarůvce', '14:45 15:45'), ('Na husarůvce', HR, '12:24 13:09')))
    # --- Třinec, town
    L = '701'; line(L, sim(L, '701', 30, ('Sosna nemocnice', 'Sosna nemocnice', '12:00', dict(stops_via=['Zobawa']))))
    L = '702'
    line(L, sim(L, '702', 30, ('autobusová stanice', 'Kanada, školy', '12:05'), ('Kanada, školy', 'autobusová stanice', '12:20')),
         sim(L, '702 + 704', 480, ('základní škola', 'Podlesí konečná', '12:47 13:27', dict(lines=['702+704'], road='12:47')),
             ('Podlesí konečná', 'základní škola', '13:05 13:52', dict(lines=['704'], parts=[('704', 'Podlesí konečná', 'autobusová stanice', '13:05'), ('707', 'autobusová stanice', 'základní škola', '12:45')]))))
    L = '703'
    line(L, sim(L, '703', 480, ('autobusová stanice', 'PZ konečná', '12:10 13:18 13:30 17:30'), ('PZ konečná', 'autobusová stanice', '12:25 14:03 14:05 18:12')),
         sim(L, '703 Kamionka', 480, ('Kamionka', 'PZ konečná', '13:10'), ('PZ konečná', 'Kamionka', '14:08')))
    L = '704'
    line(L, sim(L, '704', 30, ('autobusová stanice', 'Podlesí konečná', '12:15'), ('Podlesí konečná', 'autobusová stanice', '12:05')))
    L = '705'
    line(L, sim(L, '705', 480, ('autobusová stanice', 'autobusová stanice', '12:15 12:38 15:52 17:28 19:45')))
    L = '706'
    line(L, sim(L, '706', 60, ('autobusová stanice', 'Kojkovice, konečná', '12:35', dict(stops_via=['Osůvky, konečná'])), ('Kojkovice, konečná', 'autobusová stanice', '12:00', dict(stops_via=['Osůvky, konečná']))),
         sim(L, '706 Osůvky', 480, ('autobusová stanice', 'Osůvky, konečná', '12:45 13:35 14:30', dict(notvia=['Kojkovice, konečná'])), ('Osůvky, konečná', 'autobusová stanice', '13:05 14:01 14:56', dict(notvia=['Kojkovice, konečná'], k='železniční stanice'))))
    L = '707'
    line(L, sim(L, '707', 60, ('autobusová stanice', 'autobusová stanice', '12:35', dict(road='15:35'))),
         sim(L, '707 Dolní Líštná', 480, ('autobusová stanice', 'autobusová stanice', '12:10 14:39', dict(notvia=['Valovka']))))
    L = '708'
    line(L, sim(L, '708', 30, ('autobusová stanice', 'Kamionka', '12:15'), ('Kamionka', 'autobusová stanice', '12:11')))
    L = '709'
    line(L, sim(L, '709', 480, ('autobusová stanice', 'válcovna C', '13:30 13:55'), ('válcovna C', 'Kamionka', '14:06 14:15', dict(rt=27, parts=[('709', 'válcovna C', 'Pod Kanadou', '14:15'), ('709', 'Pod Kanadou', 'autobusová stanice', '14:16'), ('709', 'autobusová stanice', 'Kamionka', '15:02')])), ('Kamionka', 'autobusová stanice', 'empty', dict(rt=10))),
         sim(L, '709 Kamionka', 480, ('autobusová stanice', 'Kamionka', '14:15 15:02', dict(k='Terasa konečná', notvia=['Kanada, školy'])), ('Kamionka', 'autobusová stanice', 'empty', dict(rt=10))),
         sim(L, '709 Kanada', 480, ('Kanada, školy', 'Kamionka', '13:25 14:15 15:07', dict(k='Terasa konečná')), ('Kamionka', 'Kanada, školy', 'empty', dict(rt=15))))
    L = '710'
    line(L, sim(L, '710', 480, ('Kanada, školy', 'Kamionka', '14:13'), ('Kamionka', 'Kanada, školy', 'empty', dict(rt=15))))
    L = '711'
    line(L, sim(L, '711', 480, ('autobusová stanice', 'Sosna nemocnice', '14:17'), ('Sosna nemocnice', 'autobusová stanice', 'empty', dict(rt=10))))
    L = '712'
    line(L, sim(L, '712', 60, ('železniční stanice', 'Tyra, hájenka', '12:39', dict(k='Tyra, pila', rt=30)), ('Tyra, hájenka', 'železniční stanice', '12:11', dict(road='15:01'))),
         sim(L, '712 peak', 480, ('autobusová stanice', 'Tyra, hájenka', '12:30 15:15', dict(road='12:30')), ('Tyra, hájenka', 'autobusová stanice', '12:55 15:45')),
         sim(L, '712 Kozinec', 480, ('autobusová stanice', 'pod Kozincem', '14:35'), ('pod Kozincem', 'autobusová stanice', '14:58')))
    L = '713'
    line(L, sim(L, '713', 60, ('autobusová stanice', 'Guty, konečná', '12:45'), ('Guty, konečná', 'autobusová stanice', '12:05')))
    L = '714'
    line(L, sim(L, '714', 60, ('autobusová stanice', 'Oldřichovice, ves', '12:37', dict(road='14:30')), ('Oldřichovice, ves', 'autobusová stanice', '12:03')))
    L = '715'
    line(L, sim(L, '715', 60, ('Sosna nemocnice', 'Sosna nemocnice', '12:10 12:50', dict(road='12:10'))))
    L = '716'
    line(L, sim(L, '716', 480, ('autobusová stanice', 'Guty, konečná', '14:25'), ('Guty, konečná', 'autobusová stanice', '15:00')))
    # --- Český Těšín, town
    ZS = 'Český Těšín, železniční stanice'
    L = '721'
    line(L, sim(L, '721', 40, (ZS, ZS, '12:11', dict(road='14:51'))),
         sim(L, '721 Mosty', 60, (ZS, 'osada Antoníček', '12:55'), ('osada Antoníček', 'Nová Tovární točna', '12:19'), ('Nová Tovární točna', ZS, 'empty', dict(rt=4))))
    L = '722'; line(L, sim(L, '722', 40, (ZS, ZS, '12:05')))
    L = '723'
    line(L, sim(L, '723', 60, (ZS, 'Horní Žukov, točna', '12:35'), ('Horní Žukov, točna', ZS, '12:00')))
    L = '724'
    line(L, sim(L, '724', 80, (ZS, 'centrální hřbitov', '12:53'), ('centrální hřbitov', ZS, '13:06', dict(lay=0))))
    L = '725'
    line(L, sim(L, '725', 480, (ZS, 'Nová Tovární točna', '13:52 17:50'), ('Nová Tovární točna', ZS, '14:07 18:07')))
    # --- Těšínsko
    CT, TR = 'Český Těšín, autobusová stanice', 'Třinec, autobusová stanice'
    L = '730'
    line(L, sim(L, '730', 480, ('Havířov, Město, železniční stanice', 'Jablunkov, autobusová stanice', '14:35'), ('Jablunkov, autobusová stanice', 'Havířov, Město, železniční stanice', '14:30')))
    L = '731'
    line(L, sim(L, '731', 480, (CT, 'Albrechtice, střed', '15:38', dict(notvia=['Důl Darkov'])), ('Albrechtice, střed', CT, '16:05', dict(notvia=['Důl Darkov']))),
         sim(L, '731 Darkov', 480, ('Svibice, Slovenská', 'Důl Darkov', '12:35'), ('Důl Darkov', 'Svibice, Slovenská', '14:09')))
    L = '732'
    HV = 'Havířov, Město, železniční stanice'
    line(L, sim(L, '732 + 783', 60, (HV, 'Jablunkov, autobusová stanice', '12:57', dict(lines=['732+783'], rt=98)), ('Jablunkov, autobusová stanice', HV, '12:38', dict(lines=['783+732'], rt=88))),
         sim(L, '732', 60, (TR, HV, '12:35'), (HV, TR, '12:27')))
    L = '733'
    line(L, sim(L, '733', 60, (CT, 'U Stonávky', '12:31'), ('U Stonávky', CT, '12:54')))
    L = '734'
    line(L, sim(L, '734', 120, (CT, TR, '12:20'), (TR, CT, '13:30')))
    L = '735'
    line(L, sim(L, '735', 60, (CT, 'Těrlicko, obecní úřad', '12:51', dict(k='Těrlicko, střed')), ('Těrlicko, obecní úřad', CT, '12:49', dict(knot='Těrlicko, střed'))),
         sim(L, '735 Třinec', 480, (TR, 'Těrlicko, střed', '14:15'), ('Těrlicko, střed', TR, '12:39')),
         sim(L, '735 + 751', 480, ('Podlesí, Těšínská', 'Střítež, železniční zastávka', '14:08', dict(lines=['735+751'])), ('Střítež, železniční zastávka', 'Podlesí, Těšínská', 'empty', dict(lines=['735+751'], rt=25))))
    L = '736'
    line(L, sim(L, '736', 60, (CT, 'Chotěbuz, hájenka', '12:22'), ('Chotěbuz, hájenka', CT, '12:43')))
    L = '738'
    FR = 'Karviná, Fryštát, autobusové nádraží'
    line(L, sim(L, '738', 30, ('Svibice, Slovenská', FR, '12:17'), (FR, 'Svibice, Slovenská', '12:07', dict(stops_via=['Nové Město, úřad práce']))),
         sim(L, '738 Jäkl', 480, ('Svibice, Slovenská', 'Hranice, Jäkl', '13:07'), ('Hranice, Jäkl', 'Svibice, Slovenská', '14:15')))
    L = '739'
    FM = 'Frýdek-Místek, Frýdek, autobusové nádraží'
    line(L, sim(L, '739', 480, (CT, FM, '14:15'), (FM, CT, '15:00')),
         sim(L, '739 Tošanovice', 480, (CT, 'Horní Tošanovice, statek', '13:45 17:51', dict(notvia=[FM])), ('Horní Tošanovice, statek', CT, '14:07 18:10', dict(notvia=[FM], lay=0))))
    for L, b in (('740', '14:27'), ('741', '14:25')):
        line(L, sim(L, L, 480, (FR, 'hlavní brána', {'740': '12:28', '741': '12:34'}[L]), ('hlavní brána', FR, b)))
    L = '743'
    line(L, sim(L, '743', 60, ('Střítež, Obecní úřad', 'Řeka, konečná', '12:05'), ('Řeka, konečná', 'Střítež, Obecní úřad', '12:35')),
         sim(L, '743 Hnojník', 480, ('Hnojník, škola polská', 'Řeka, konečná', '13:16 14:16'), ('Řeka, konečná', 'Hnojník, škola polská', '13:35 14:35', dict(lay=0))))
    L = '745'
    LH = 'Komorní Lhotka, konečná'
    line(L, sim(L, '745', 60, (LH, 'Třanovice, křižovatka', '12:37'), ('Třanovice, křižovatka', LH, '12:05')),
         sim(L, '745 Hnojník', 480, (LH, 'Hnojník, obch.stř.', '12:27 14:17 15:20', dict(notvia=['Třanovice, křižovatka'])), ('Hnojník, obch.stř.', LH, '13:04 14:34 15:36', dict(notvia=['Třanovice, křižovatka'], road='13:04'))))
    L = '747'
    line(L, sim(L, '747', 60, (CT, 'Hnojník, obch.stř.', '12:35', dict(k='Střítež, Obecní úřad')), ('Hnojník, obch.stř.', CT, '12:05')))
    L = '748'
    line(L, sim(L, '748', 480, (TR, 'Řeka, konečná', '14:25'), ('Řeka, konečná', TR, '15:05')))
    L = '750'
    line(L, sim(L, '750', 60, (TR, FM, '12:31'), (FM, TR, '12:30')),
         sim(L, '750 peak', 480, (FM, TR, '13:00'), (TR, FM, '14:20')))
    L = '751'
    line(L, sim(L, '751', 480, (TR, FM, '12:20 14:30 15:35'), (FM, TR, '13:25 14:30 18:30')))
    L = '752'
    line(L, sim(L, '752', 480, ('Anenská', TR, '13:15 14:35 15:35 16:40'), (TR, 'Anenská', '14:10 15:20 16:30 17:30')))
    L = '754'
    line(L, sim(L, '754', 60, (TR, CT, '12:16'), (CT, TR, '12:25')),
         sim(L, '754 peak', 480, (CT, TR, '12:55'), (TR, CT, '13:36')))
    # --- Třinecko, Jablunkovsko
    L = '763'
    Z = 'Vendryně, Záolší, konečná'
    line(L, sim(L, '763 + 766', 480, (TR, Z, '12:37 13:37 14:52', dict(road='12:37')), (Z, TR, '13:06 14:06 15:21', dict(lines=['766']))))
    L = '764'
    line(L, sim(L, '764', 60, (TR, TR, '12:35', dict(stops_via=['Bystřice, Centrum']))))
    L = '766'
    line(L, sim(L, '766', 480, (TR, TR, '13:35 15:40', dict(road='15:40'))))
    L = '768'
    line(L, sim(L, '768', 480, (TR, 'Vendryně, vápenka', '12:41 14:30', dict(road='12:41')), ('Vendryně, vápenka', TR, '13:02 15:02')))
    L = '769'
    line(L, sim(L, '769', 60, (TR, 'Vendryně, konečná', '12:35'), ('Vendryně, konečná', TR, '12:00')))
    L = '770'
    BY, PS = 'Bystřice, železniční stanice', 'Bystřice, Paseky, konečná'
    line(L, sim(L, '770', 60, (TR, PS, '12:25', dict(stops_via=['Suchý'])), (PS, TR, '12:02', dict(rt=33, parts=[('770', PS, BY, '18:00'), ('771', BY, TR, '14:10')]))))
    L = '771'
    line(L, sim(L, '771', 60, (TR, 'Nýdek, náměstí', '12:30', dict(notvia=['Setinka'], road='17:30')), ('Nýdek, náměstí', TR, '12:00', dict(notvia=['Setinka']))),
         sim(L, '771 Hluchová', 480, (BY, 'Hluchová, Setinka', '12:25 15:11'), ('Hluchová, Setinka', BY, '12:47 15:42')))
    L = '772'
    line(L, sim(L, '772', 480, (TR, 'Gora, konečná', '12:10 14:18 15:40'), ('Gora, konečná', TR, '12:45 15:51 16:45')))
    L = '773'
    line(L, sim(L, '773', 480, (BY, 'Pod Sošovem', '12:24 15:04', dict(lines=['773'], rt=14)), ('Pod Sošovem', BY, '12:44 15:21')))
    L = '776'
    line(L, sim(L, '776', 480, ('Jablunkov, autobusová stanice', 'hlavní brána', '12:20'), ('hlavní brána', 'Jablunkov, autobusová stanice', '14:25')))
    JB, NV = 'Jablunkov, autobusová stanice', 'Návsí, železniční stanice'
    L = '781'
    line(L, sim(L, '781', 60, (NV, 'Šance, opevnění', '12:03', dict(rt=26, notvia=['Hrčava, konečná'])), ('Šance, opevnění', NV, '12:30')),
         sim(L, '781 Hrčava', 480, (TR, 'Hrčava, konečná', '12:50 14:23 18:27'), ('Hrčava, konečná', TR, '12:16 14:06 16:06')))
    L = '782'
    line(L, sim(L, '782', 480, (NV, 'Radvanov, konec', '14:55'), ('Radvanov, konec', JB, '15:05'), (JB, NV, 'empty', dict(rt=3))))
    L = '783'
    line(L, sim(L, '783', 60, (TR, 'Bukovec, škola', '12:13', dict(road='15:13')), ('Bukovec, škola', TR, '12:32', dict(notvia=['Hraniční přechod']))),
         sim(L, '783 Návsí', 60, (NV, 'Bukovec, škola', '12:05', dict(road='16:00')), ('Bukovec, škola', NV, '12:37', dict(road='15:15'))),
         sim(L, '783 Písečná', 60, (NV, 'točna Písečná', '12:30'), ('točna Písečná', NV, '12:50')),
         sim(L, '783 Ski areál', 480, ('Bukovec, škola', TR, '13:00', dict(via=['Hraniční přechod'])), (TR, 'Ski areál - Kempaland', '14:00', dict(notvia=['Bukovec, škola'])),
                ('Ski areál - Kempaland', JB, '15:05', dict(notvia=['Bukovec, škola'])), (JB, 'Bukovec, škola', 'empty', dict(rt=15))))
    L = '784'
    line(L, sim(L, '784', 60, (TR, 'Horní Přelač', '12:31', dict(k='Horní Lomná, střed')), ('Horní Přelač', TR, '12:31', dict(k=NV))))
    L = '786'
    line(L, sim(L, '786', 480, (JB, TR, '13:38'), (TR, JB, '14:33')),
         sim(L, '786 + 787', 480, (JB, NV, '14:35', dict(lines=['786+787'])), (NV, JB, 'empty', dict(rt=3)), (JB, 'Milíkov, Centrum', '15:30', dict(notvia=[TR])), ('Milíkov, Centrum', JB, '15:49', dict(lines=['787']))))
    L = '787'
    line(L, sim(L, '787', 60, (TR, JB, '12:30', dict(rt=53, parts=[('787', TR, 'Milíkov, pila', '12:35'), ('787', 'Milíkov, pila', JB, '16:05')])), (JB, TR, '12:25', dict(k='Bystřice, Na Paseky', road='20:30', rt=55))),
         sim(L, '787 Košařiska', 60, (BY, 'Košařiska, Milíř', '12:14'), ('Košařiska, Milíř', BY, '12:38', dict(k='Bystřice, Na Paseky'))))
    L = '788'
    line(L, sim(L, '788', 480, (JB, 'Lísky, konečná', '15:12'), ('Lísky, konečná', JB, '15:20')))
    # --- Ostrava – Rožnov
    L = '980'
    OS, RO, FN = 'Ostrava, Mor.Ostrava, Náměstí Republiky', 'Rožnov p.Radh., autobusová stanice', 'Frenštát p.Radh., u škol'
    line(L, sim(L, '980', 30, (OS, RO, '12:23', dict(road='13:40')), (RO, OS, '12:05', dict(road='14:05'))))
    L = '985'
    line(L, sim(L, '985 Frenštát', 90, (OS, FN, '12:28', dict(notvia=[RO], road='14:33')), (FN, OS, '12:37', dict(notvia=[RO], road='12:47'))),
         sim(L, '985 Rožnov', 120, (OS, RO, '13:07', dict(road='12:20')), (RO, OS, '13:30')))
    return LINES

def apply(c):
    """the state's lines and texts (its own page, "ODIS Tesinsko Trinecko Frydecko.html", is the drawing board of the three per-kraj pages)"""
    from notes_2026_12_22 import NOTES, LEFT
    build()
    c['lines'] = {L: dict(x, note=NOTES[L]) for L, x in LINES.items()}
    c['unmodelled'] = {L: r for v in LEFT.values() for L, r in v}
    c['owner_checks'] = []
    c['network_state'] = [
        ['in', 'Four regional contract areas and three town networks', 'Českotěšínsko (licences 871xxx), Frýdecko-Místecko (863xxx), Frýdlantsko (864xxx), Jablunkovsko and Třinecko '
         '(861xxx) of Transdev Slezsko; the town lines of Frýdek-Místek (865xxx, Transdev Slezsko), Český Těšín (875xxx) and Třinec (866xxx), both ARRIVA autobusy.'],
        ['in', 'Timetable of Tuesday 15 Dec 2026', 'Every trip used runs on all five workdays of that week. The Český Těšín diversion of 721 and 722 by Nová Tovární (to 30 Apr 2027) is modelled as it runs.'],
        ['out', '365, 371, 662 and the lines of Novojičínsko', '365 is on Karvinsko; 331, 371, 379, 621, 655, 662, 670, 690 and 698 are on Novojičínsko.']]

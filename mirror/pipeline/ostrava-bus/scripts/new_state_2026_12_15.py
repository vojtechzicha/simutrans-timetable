"""The Ostrava bus sheet on the timetable of Tue 15 Dec 2026 (per-kraj page "Ostrava: buses"); first read on 12 Dec 2026, redone on 22 Dec
2026 against the save (export of 22 Dec 16:22, ../local-rail/data/raw/save/2026-12-22/msk_*.tsv).

    python3 -I scripts/new_state_2026_12_15.py      (from pipeline/ostrava-bus)

Writes data/derived/2026-12-15/ (trips.json, versions.json, line_class.json, coach_000273.json) and states/2026-12-15.json.
The published sheet (state of 30 Sep 2026, `run.py`) is not touched: this script imports no pipeline module that writes, and
writes only into the two folders above. The page is drawn by ../kraj/adapters/ostrava-bus.py from the published cards plus this state.

Sources: CIS JŘ JDF export of 11 Dec 2026 (../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip: DPO licences 915021-915201, versions valid
13 Dec 2026 - 3 Jul 2027). Trips of Tue 15 Dec, each checked against Mon-Fri 14-18 Dec (a trip that does not run on all five workdays is
named in line_class.json; only 83 has any). The export links no two DPO trips (no Navaznosti rows): no DPO bus runs through as another line.

What a card of the state is: a line where something is to be typed in the game. The rule (22 Dec 2026): the game stays as it is unless
 (a) nobody can board there (both entries of a terminus are All off), (b) the line cannot run its slots with the buses it has, on the
 15 Dec running times with a turn of at least 2 minutes, (c) its slots miss the 15 Dec trips by 2 min or more where the right value is
 known, or (d) it lacks a stop, or runs by another road than the 15 Dec trips. Everything else that differs between the card and the
 game is listed in KEEP below with its reason; the page names it under To check (../kraj/ostrava_bus_check.py proves that every
 difference is on one of the two lists).
Every `chk` line is what the check compares with the export: (game line, entry number, field, value in the save, value to type).

Joined lines: the draft of 12 Dec joined 21 + 81, 22 + 30, 32 + 33, 76 + 64 and 49A + 54 by the rule of 11 Dec. All five are switching joins
(everyone gets off): 21 + 81 needs 9 buses for 8, 22 + 30, 76 + 64 and 54 + 49A tie, 32 + 33 saves one bus with an 8-entry circuit. The
lines stay apart as the save has them; each card names the turn (NOTES in ../kraj/ostrava_bus_spec.py).
"""
import collections, csv, datetime as dt, importlib.util, io, json, os, re, statistics, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))           # pipeline/ostrava-bus
PIPE = os.path.dirname(ROOT)
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
T = _load('tramlib', os.path.join(PIPE, 'ostrava', 'scripts', 'lib.py'))       # read-only helpers (JDF reader, version rule, pattern_need)
C = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))
nm0 = T.make_nm(C); AL = C['terminus_alias']
def nm(s): return re.sub(r',\s*$', '', nm0(s)).strip()
al = lambda x: AL.get(x, x)
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
D = '2026-12-15'; DAY = dt.date(2026, 12, 15); WEEK = [dt.date(2026, 12, d) for d in range(14, 19)]
JDF = os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-11')
OUT = os.path.join(ROOT, 'data', 'derived', D); os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.join(ROOT, 'states'), exist_ok=True)

# ---------------------------------------------------------------- 1. the trips of 15 Dec
def trips_of(tables, d):
    """T.jdf_trips, with the stops that share a minute in the order the bus calls at them: the shared reader sorts by time only, so on the
    way back (even trip numbers, stop numbers falling) two stops of one minute came out the wrong way round (Bartovice, U Samoobsluhy /
    Ještěrka on 28, Uhelné sklady / Koksovna on 24)"""
    zast = {r[0]: ','.join(x for x in r[1:4] if x) for r in tables['Zastavky']}; call = collections.defaultdict(list)
    for r in tables['Zasspoje']:
        ia, idp = (10, 11) if len(r) >= 15 else (9, 10) if len(r) >= 12 else (8, 9)
        a, p = T._mins(r[ia]), T._mins(r[idp]); t = p if p is not None else a
        if t is not None: call[int(r[1])].append((int(r[2]), zast[r[3]], a if a is not None else t, t))
    out = T.jdf_trips(tables, d)
    for t in out:
        st = sorted(call[t['sp']], key=lambda x: (x[3], x[0] if t['sp'] % 2 else -x[0]))
        t.update(stops=[x[1] for x in st], times=[x[3] for x in st], fr=st[0][1], to=st[-1][1], dep=st[0][3], arr=st[-1][2])
    return out

vers = []
Z = {n: zipfile.ZipFile(os.path.join(JDF, n)) for n in ('JDF_bus.zip',)}
for zn, z in Z.items():
    for n in z.namelist():
        try: inner = zipfile.ZipFile(io.BytesIO(z.read(n)))
        except zipfile.BadZipFile: continue
        ln = [x for x in inner.namelist() if x.lower().startswith('linky')]
        if not ln: continue
        for r in csv.reader(io.StringIO(inner.read(ln[0]).decode('cp1250').replace(';\r\n', '\n').replace(';\n', '\n'))):
            if not r or not (r[0].startswith('915') or r[0] == '000273'): continue
            ds = [dt.datetime.strptime(x, '%d%m%Y').date() for x in r[3:] if re.fullmatch(r'\d{8}', x)]
            vers.append(dict(zip=zn, inner=n, line=r[0], name=r[1], ic=r[2], valid_from=ds[0].isoformat(), valid_to=ds[1].isoformat()))
key = lambda t: (tuple(t['stops']), tuple(t['times']))
trips, cls, chosen = {}, {}, {}
for code in sorted({v['line'] for v in vers if v['line'].startswith('915') and (21 <= int(v['line'][3:]) <= 99 or v['line'] == '915201')}):
    L = str(int(code[3:])); vs = [v for v in vers if v['line'] == code]
    per = {}
    for d in WEEK:
        v = T.pick_version(vs, d); per[d] = (v, trips_of(T.jdf_tables(Z[v['zip']], v['inner']), d) if v else [])
    if L in ('44', '79'):                                                       # an error of the export: DPO's own timetable has Svinov, PZ Dubí
        fx = lambda s: 'Ostrava,Svinov,PZ Dubí' if s == 'Ostrava,Vítkovice,PZ Rudná' else s
        for v_, ts in per.values():
            for t in ts: t.update(stops=[fx(x) for x in t['stops']], fr=fx(t['fr']), to=fx(t['to']))
    v, tr = per[DAY]; chosen[L] = v
    notall = [t for t in tr if not all(any(key(t) == key(u) for u in per[d][1]) for d in WEEK)]
    deps = sorted(t['dep'] for t in tr)
    c = 'peak' if any(780 <= x < 1140 for x in deps) else 'morning' if any(270 <= x < 1320 for x in deps) else 'night' if deps else 'none'
    cls[L] = dict(cls=c, name=v['name'] if v else '', trips=len(tr), first=hm(deps[0]) if deps else None, last=hm(deps[-1]) if deps else None,
                  not_every_workday=[[t['sp'], hm(t['dep']), nm(t['fr']), nm(t['to'])] for t in notall],
                  by_day={d.isoformat(): sorted(hm(t['dep']) for t in per[d][1] if 780 <= t['dep'] < 1140) for d in WEEK} if notall else None)
    trips[L] = tr
json.dump(trips, open(os.path.join(OUT, 'trips.json'), 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(dict(all=vers, chosen=chosen), open(os.path.join(OUT, 'versions.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(cls, open(os.path.join(OUT, 'line_class.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# coach 000273: the trips cross midnight three times, so Zasspoje is read in its own order (trip 1 rising, trip 2 falling) and cut to
# its Czech calls (Zastavky country CZ; customs points, "CLO", are not stops)
# Two versions are in force: the one of 14 Jun 2026 closes Mladá Boleslav, Hradec Králové and Pardubice until 14 Dec 2026 and gives no times for them; the
# older one (11 Aug 2024 - 10 Aug 2029) has the same minutes to Praha and the three stops, which are open again on 15 Dec.
v273 = max((v for v in vers if v['line'] == '000273' and v['valid_from'] <= DAY.isoformat() <= v['valid_to']),
           key=lambda v: sum(1 for r in T.jdf_tables(Z[v['zip']], v['inner'])['Zasspoje'] if r[10] or r[11]))
CZ = {tuple(r[1:4]) for v in vers if v['line'] == '000273' for r in T.jdf_tables(Z[v['zip']], v['inner'])['Zastavky'] if r[5] == 'CZ' and r[3] != 'CLO'}
tb = T.jdf_tables(Z[v273['zip']], v273['inner']); zs = {r[0]: r for r in tb['Zastavky']}; coach = []
for sp in sorted({r[1] for r in tb['Zasspoje']}, key=int):
    rows = sorted((r for r in tb['Zasspoje'] if r[1] == sp), key=lambda r: int(r[2]))
    if int(rows[0][9] or 0) > int(rows[-1][9] or 0): rows = rows[::-1]             # km falling: read from the trip's own start
    calls = []
    for r in rows:
        z = zs[r[3]]
        if tuple(z[1:4]) not in CZ: continue
        name = ', '.join(x for x in (z[1], z[2], z[3]) if x)
        calls.append(dict(stop=name, arr=r[10] and r[10][:2] + ':' + r[10][2:], dep=r[11] and r[11][:2] + ':' + r[11][2:]))
    coach.append(dict(trip=int(sp), calls=calls))
json.dump(dict(version=v273['inner'], valid=[v273['valid_from'], v273['valid_to']], days='every day', trips=coach),
          open(os.path.join(OUT, 'coach_000273.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- 2. helpers
P = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
def match(L, fr, to, via=None, notvia=None):
    out = []
    for t in trips[L]:
        ns = [nm(x) for x in t['stops']]
        if al(ns[0]) != al(fr) or al(ns[-1]) != al(to): continue
        if via and not any(via in x for x in ns): continue
        if notvia and any(notvia in x for x in ns): continue
        out.append(t)
    return out
_MT = {}
def mturn(L):
    if L not in _MT:
        tr = [dict(t, o=al(nm(t['fr'])), d=al(nm(t['to']))) for t in trips[L]]
        _MT[L] = {a: min(3, v) for a, v in T.min_turnaround(tr).items()}
    return _MT[L]
def R(L, fr, to, every, real, t0, via=None, notvia=None, lay=None, loop=True, untimed=False):
    """one schedule row: the real minute(s) as clock times; running time = mean of the leg's trips t0-60..t0+120 (as 04_roster)"""
    tr = match(L, fr, to, via, notvia)
    rw = [t['arr'] - t['dep'] for t in tr if t0 - 60 <= t['dep'] < t0 + 120] or [t['arr'] - t['dep'] for t in tr]
    rs = [P(x) for x in real] if real else []
    return dict(line=L, fr=fr, to=to, every=every, real=[x % every for x in rs], clock=real, via=via, notvia=notvia, loop=loop, untimed=untimed,
                lay=lay if lay is not None else mturn(L).get(al(fr), 3), rt=round(sum(rw) / len(rw)) if rw else None,
                deps=sorted(t['dep'] for t in tr), typed=sorted((x - (61 if loop else 60)) % every for x in rs))
def need(rows, t0):
    Rr, RT, LY = [], [], []
    for g in rows:
        if g['untimed'] and Rr: RT[-1] += g['rt']; continue
        Rr.append(dict(every=g['every'], real=g['real'])); RT.append(g['rt']); LY.append(g['lay'])
    n, cyc, waits = T.pattern_need(Rr, RT, LY, t0)
    return dict(n=n, round=cyc, waits=waits, runtimes=RT)
def fit(g, t0, sib=()):
    """as the published cards: the longest run of slots each on a real departure (+-1 min) that overlaps the model window
    (t0-60 .. t0+120), "exact a-b (n dep.)"; real departures in the window off the run are named. Long intervals read 12:00-20:00."""
    lo, hi = (t0 - 60, t0 + 120) if g['every'] < 120 else (720, 1200)
    A = [t for t in range(lo - 240, hi + 240) if t % g['every'] in g['real']]
    dev = {t: min((d - t for d in g['deps']), key=abs) if g['deps'] else 999 for t in A}
    runs, cur = [], []
    for t in A:
        if abs(dev[t]) <= 1: cur.append(t)
        else:
            if cur: runs.append(cur)
            cur = []
    if cur: runs.append(cur)
    runs = [r for r in runs if r[-1] >= lo and r[0] < hi and (len(r) > 1 or g['every'] >= 480)]          # one lucky slot is not a pattern
    S = [t for t in A if lo <= t < hi]
    if runs:
        r = max(runs, key=lambda r: (sum(1 for t in r if lo <= t < hi), len(r)))
        ex = all(dev[t] == 0 for t in r)
        txt = f"{'exact' if ex else 'within 1 min'} {hm(r[0])}–{hm(r[-1])} ({len(r)} dep.)"
        other = [t for x in sib for t in range(lo - 60, hi + 60) if t % x['every'] in x['real']]      # slots of the card's other rows on this leg
        out = sorted(d for d in g['deps'] if lo <= d < hi and not any(abs(d - t) <= 1 for t in r) and not any(abs(d - t) <= 1 for t in other))
        if out: txt += '; outside the run: ' + ', '.join(hm(d) for d in out)
    else:
        worst = max(abs(dev[t]) for t in S) if S else None
        txt = f"up to {worst} min off in {hm(lo)}–{hm(hi)}; real: " + ', '.join(hm(d) for d in g['deps'] if lo <= d < hi)
    return dict(text=txt, slots=[hm(t) for t in S], dev=[[hm(t), dev[t]] for t in S], exact=bool(runs))

# ---------------------------------------------------------------- 3. the cards with something to type
H, V = 'Hranečník', 'Václavovice, točna'
K, HA = 'Moravská Ostrava, Křižíkova', 'Hlučín, autobusové nádraží'
DP, HB = 'Poruba, Dílny Dopravního podniku Ostrava', 'Vítkovice, Hobbymarket'
NG, SV = 'Kunčice, Nová huť jižní brána', 'Hrabůvka, Sámova'
S = {}
def row(cid, fr, to, every, real, t0, via=None, nth=0, sib=None):
    """one row of a card: Every / Offset / Also at with the real minutes and how they fit the 15 Dec trips (nth: which of the card's rows
    between the same ends; sib: the minute of the other one, whose trips are not this row's)"""
    g = R(cid[1:], fr, to, every, real, t0, via=via)
    return dict(fr=fr, to=to, via=via, nth=nth, every=every, typed=g['typed'], real=real, fit=fit(g, t0, [R(cid[1:], fr, to, every, sib, t0, via=via)] if sib else []), rt=g['rt'])
C_ = lambda line, entry, field, old, new: dict(line=line, entry=entry, field=field, old=old, new=new)
# fields: offset, also, every, type (0 regular, 2 all off), stops (old = out, new = in, after that entry), convoys, name (the stop is renamed), missing

S['l27'] = dict(kind='game', chg=[('Game line 800027K (27A), Hrabůvka, Poliklinika', 'the departure entry (every 30, Offset 7) is All off, so nobody can get on there: stop type All off → Regular'),
                                  ('Game line 800027 (27C), towards Hrabová, statek, between Tesco and Šídlovec', 'stop out: Žižkovská (the buses call there only the other way)')],
                chk=[C_('800027K', 12, 'type', '2', '0'), C_('800027', 19, 'stops', ['Žižkovská'], [])])
S['l28'] = dict(kind='values', rows_new=[row('l28', H, V, 40, ['16:04'], 960, 'střed'), row('l28', V, H, 40, ['15:47'], 960, 'U Slívy')], tt=True,
                why='From 13 Dec the buses via Václavovice, střed leave Hranečník 2 min earlier.',
                chg=[('Game line 800028, Hranečník, the round out via Václavovice, střed', 'All off Offset 25 → 23, departure Offset 26 → 24 (real 16:06 → 16:04)'),
                     ('The same round, between Šenov, Lapačka and Šenov, křižovatka k Dolní Datyni', 'stop out: Šenov, U Pekárny (no 28 calls there)'),
                     ('The other round and the buses', 'unchanged (Václavovice, točna has no timetable in the game: the bus turns at once, as in reality)')],
                chk=[C_('800028', 0, 'offset', '25', '23'), C_('800028', 1, 'offset', '26', '24'), C_('800028', 14, 'stops', ['Šenov, U Pekárny'], [])])
S['l32'] = dict(kind='game', tt=True, rows_new=[row('l32', 'Přívoz, Outlet centrum', K, 60, ['14:31'], 960, sib=['14:02']), row('l32', 'Přívoz, Outlet centrum', K, 60, ['14:02'], 960, nth=1, sib=['14:31'])], chg=[('Game lines 800032 (32A) and 800032P (32B), Přívoz, Outlet centrum', 'the departure entries (every 60, Offset 31 and Offset 2) are All off, so nobody can get on there: stop type All off → Regular on both'),
                                  ('Game line 800032P (32B), towards Outlet centrum, between Hálkova and Outlet centrum', 'stop out: Přívoz, Hlučínská, which is in twice (only the 32A road calls there)')],
                chk=[C_('800032', 1, 'type', '2', '0'), C_('800032P', 1, 'type', '2', '0'), C_('800032P', 17, 'stops', ['Přívoz, Hlučínská'], [])])
S['l33'] = dict(kind='need', designed={'7758': 'designed, not recorded that day: 42 weekday records on line 33, last 2026-06-22 (line history)'}, designed_type='Solaris Urbino 12 III', tt=True,
                why='From 13 Dec 33 runs 1 to 2 min longer: a bus comes in to Křižíkova at :29 and :59, a minute after its next departure, so the line needs 2 buses.',
                chg=[('Game line 800033, bus in', '7758 (Solaris Urbino 12 III, Garáže Hranečník): 2 buses for 1'), ('Values', 'unchanged')],
                chk=[C_('800033', None, 'convoys', 1, 2)])
S['l34'] = dict(kind='need', sim='34B', rows_new=[row('l34', HA, K, 20, ['14:38'], 880)], designed={'5016': 'designed, not recorded that day: 53 weekday records on line 34, last 2026-06-26 (line history); seen on 34 on 22 Dec 2026'}, designed_type='Solaris Urbino 12 IV electric', tt=True,
                why='From 13 Dec Křižíkova – Hlučín, autobusové nádraží takes 29 and 31 min, so the round no longer fits in 60 min: 34B needs 4 buses. '
                    'Hlučín leaves 2 min earlier, so the bus has 2 min to turn at Křižíkova.',
                chg=[('Game line 800034 (34B), Hlučín, autobusové nádraží', 'All off Offset 19 → 17 (real :00 → :58)'),
                     ('Bus in', '5016 (Solaris Urbino 12 IV electric, Garáže Hranečník): 4 buses for 3'), ('Game line 800034B (34A)', 'unchanged')],
                chk=[C_('800034', 20, 'offset', '19', '17'), C_('800034', None, 'convoys', 3, 4)])
S['l37'] = dict(kind='game', chg=[('Game line 800037, towards Náměstí Republiky, between Bytostav and Svinov, náměstí', 'stops out: Fibichova, Jelínkova; stop in: Svinov, Malá strana (as the other way)')],
                chk=[C_('800037', 41, 'stops', ['Fibichova', 'Jelínkova'], ['Malá strana'])])
S['l40'] = dict(kind='game', chg=[('Game line 800040G (40C), towards Plesná, Globus, between Poruba, Opavská and Globus', 'stop in: Plesná, U Osošníku (not in the game yet: build it; 47 calls there too)')],
                chk=[C_('800040G', 34, 'stops', [], ['U Osošníku'])])
S['l44'] = dict(kind='game', chg=[('Game line 800044D (44C), towards Dubí, between Svinov, mosty and Dubí', 'stop in: Svinov, PZ Dubí')],
                chk=[C_('800044D', 17, 'stops', [], ['průmyslová zóna Dubí'])])
S['l45'] = dict(kind='values', rename={'Vítkovice, průmyslová zóna Rudná': HB}, title='Vítkovice, Hobbymarket – Poruba, Dílny Dopravního podniku Ostrava', tt=True,
                rows_new=[row('l45', HB, DP, 20, ['15:02'], 860)],
                why='From 13 Dec the terminus Vítkovice, PZ Rudná is called Vítkovice, Hobbymarket and a new stop about 300 m to the north has the name PZ Rudná. The '
                    'buses call there both ways, at Důl Jeremenko towards Hobbymarket, and leave Hobbymarket 2 min earlier.',
                chg=[('Stop Vítkovice, PZ Rudná', 'rename it to Vítkovice, Hobbymarket (45\'s terminus, same place), then build the new Vítkovice, PZ Rudná about 300 m north of it (62 calls there too)'),
                     ('Game line 800045, Hobbymarket, the departure entry', 'Offset 4 → 2 (real :04 → :02)'),
                     ('Towards Hobbymarket', 'stops in: Svinov, Malá strana (between Bytostav and Jelínkova), Svinov, Fibichova (between Jelínkova and U Korýtka), Důl Jeremenko and the new PZ Rudná (between Bivojova and Hobbymarket); stop out: Shopping Park (the buses call there only towards Poruba)'),
                     ('Towards Poruba', 'stops in: the new PZ Rudná (between Hobbymarket and Bivojova), Svinov, Malá strana (between Jelínkova and Bytostav)'),
                     ('Buses', 'unchanged: 5')],
                chk=[C_('800045', 22, 'name', 'Vítkovice, PZ Rudná', 'Vítkovice, Hobbymarket'), C_('800045', 23, 'offset', '4', '2'),
                     C_('800045', 11, 'stops', [], ['Malá strana']), C_('800045', 13, 'stops', [], ['Fibichova']), C_('800045', 21, 'stops', [], ['Důl Jeremenko', 'průmyslová zóna Rudná']),
                     C_('800045', 23, 'stops', [], ['průmyslová zóna Rudná']), C_('800045', 33, 'stops', [], ['Malá strana']), C_('800045', 16, 'stops', ['Shopping Park'], [])])
S['l46'] = dict(kind='game', sim='46A', tt=True, rows_new=[row('l46', 'Krásné Pole', 'Polanka', 30, ['14:21'], 960), row('l46', 'Polanka', 'Krásné Pole', 30, ['14:14'], 960)],
                why='46A leaves both ends at the timetable\'s minutes: Krásné Pole at :21 and :51 (two more trips leave at 15:36 and 16:06), Polanka at :14 and :44. With 46B the buses leave Svinov, mosty for Polanka every 15 min.',
                chg=[('Game line 800046 (46A), Krásné Pole', 'All off Offset 13 → 20, departure Offset 14 → 21 (real :14 → :21)'),
                     ('Towards Polanka, between Francouzská and Jižní svahy', 'stop in: Poruba, Kubánská (as the other way)'),
                     ('Towards Krásné Pole, between Záuliční and Krásné Pole, škola', 'stop out: Družební (the buses call there only the other way)'),
                     ('Polanka and the buses', 'unchanged: Offset 13 and 14, 4 buses')],
                chk=[C_('800046', 42, 'offset', '13', '20'), C_('800046', 43, 'offset', '14', '21'), C_('800046', 56, 'stops', [], ['Kubánská']), C_('800046', 37, 'stops', ['Družební'], [])])
S['l47'] = dict(kind='game', chg=[('Game line 800047, towards Plesná', 'stops in: Plesná, U Osošníku (between Spojovací and Kopaniny) and Plesná, Stavebniny (between Vlnitá and Plesenka)'),
                                  ('Towards Studentská', 'stops in: Plesná, Liščí (between Plesenka and Plesná, statek) and Plesná, U Osošníku (between Kopaniny and Spojovací)'),
                                  ('Stops to build', 'Plesná, U Osošníku and Plesná, Liščí are not in the game yet')],
                chk=[C_('800047', 9, 'stops', [], ['U Osošníku']), C_('800047', 12, 'stops', [], ['Stavebniny']), C_('800047', 21, 'stops', [], ['Liščí']), C_('800047', 23, 'stops', [], ['U Osošníku'])])
_J = "<td>Hrabová, průmyslová zóna jih</td><td class='arr'>&rarr;</td><td>Zábřeh, "
S['l48'] = dict(kind='game', text_edits=[       # from 13 Dec the 14:07 runs to Pískové doly too, not to Kotva
                    (f"<tr>{_J}Kotva</td><td class='n'>single trip</td><td class='n mono'>:07</td><td class='n'>21 min</td></tr>", ''),
                    (f"{_J}Pískové doly</td><td class='n'>single trip</td><td class='n mono'>:13</td>", f"{_J}Pískové doly</td><td class='n'>2 trips</td><td class='n mono'>:07 :13</td>"),
                    ("<tr class='all'><td>Hrabová, průmyslová zóna jih &rarr; Zábřeh, Kotva</td><td colspan='5'>variant or garage run at 14:07, not scheduled. Its minutes are folded into the Hrabová, průmyslová zóna jih &rarr; Poruba, Opavská row.</td></tr>", ''),
                    ("variant or garage run at 14:13,", "variant or garage run at 14:07, 14:13,")],
                chg=[('Game line 800048, bus in', '7878 (Solaris Urbino 18 IV CNG, Garáže Hranečník): the line needs 11 buses (every 10, a round of 110 min), the game has 10'),
                                  ('Towards Poruba, between Hrabová, Tesco and Hrabůvka, Benzina', 'stop out: Žižkovská (the buses call there only the other way)')],
                chk=[C_('800048', None, 'convoys', 10, 11), C_('800048', 36, 'stops', ['Žižkovská'], [])])
S['l49'] = dict(kind='game', chg=[('Game line 800049 (49B), between sad Boženy Němcové and Bohumínská', 'stop in: Muglinov, Keramická, on all six runs (three each way)'),
                                  ('The third run out (Offset 34), between Svinov, mosty and Nová Ves, vodárna', 'stop out: Nová Ves (no 49 calls there)')],
                chk=[C_('800049', i, 'stops', [], ['Keramická']) for i in (16, 51, 85, 117, 152, 184)] + [C_('800049', 147, 'stops', ['Nová Ves'], [])])
S['l56'] = dict(kind='game', tt=True, chg=[('Game line 800056K (56A): the values of the two ends are swapped. Křižíkova (the All off entry at Plynárny)', 'Offset 10 → 28, Also at 48 → 41'),
                                  ('Ludgeřovice, kostel (the All off entry at Ludgeřovice, Nádražní)', 'Offset 28 → 10, Also at 41 → 48')],
                chk=[C_('800056K', 0, 'offset', '10', '28'), C_('800056K', 0, 'also', '48', '41'), C_('800056K', 12, 'offset', '28', '10'), C_('800056K', 12, 'also', '41', '48')])
S['l57'] = dict(kind='game', chg=[('Game line 800057 (57 garáže), between Vítkovice, Mírové náměstí and Štramberská', 'stop out: Stará Ocelárna; stops in: Kotkova, Nová ocelárna, Drátovny (Romo in the game), Lékařská fakulta (the road of 57)')],
                chk=[C_('800057', 10, 'stops', ['Stará Ocelárna'], ['Kotkova', 'Nová ocelárna', 'Drátovny', 'Lékařská fakulta'])])
_f = lambda g, t0: dict(text=fit(g, t0)['text'])
def one(cid, fr, to, real, note):                                              # a row of the round of 62: one real trip a slot
    g = R(cid[1:], fr, to, 480, [real], 880); assert P(real) in g['deps'], (cid, real)
    return dict(fr=fr, to=to, via=None, every=480, typed=g['typed'], real=[real], fit=dict(text=note), rt=g['rt'])
NJ = 'Hrabůvka, náměstí Ostrava-Jih'
S['l62'] = dict(kind='build', rename={'Kunčice, Nová huť garáže': NG}, tt_pairs=[(NG, SV), (NJ, NG)],
                rows_all=[one('l62', NG, SV, '14:10', 'exact: the 14:10'), dict(fr=SV, to=NG, empty=True, fit=dict(text='no timetable: the bus goes back empty')),
                          one('l62', NG, SV, '15:02', 'exact: the 15:02'), one('l62', NJ, NG, '12:54', 'exact: the 12:54')],
                why='62 has three trips in the afternoon: 12:54 to Nová huť, 14:10 and 15:02 back, before and after the shift change. One bus runs them all as they are, every 480: after the 14:10 it goes '
                    'back empty, after the 15:02 it waits for the next trip from náměstí Ostrava-Jih. From 13 Dec 62 also calls at the new Vítkovice, PZ Rudná.',
                chg=[('Game line 800062', 'the game has no line 62: build this card, one round of three timed entries, each every 480: Nová huť jižní brána Offset 309, Nová huť jižní brána Offset 361, '
                                          'náměstí Ostrava-Jih Offset 233; bus 7158. The stop Vítkovice, PZ Rudná is the new one (see 45)')],
                chk=[C_('800062', None, 'missing', None, None)])
r62 = S['l62']['rows_all']; t62 = [P(r62[0]['real'][0]), P(r62[2]['real'][0]), P(r62[3]['real'][0]) + 480]; rt62 = [r62[0]['rt'], r62[2]['rt'], r62[3]['rt']]
assert t62[0] + 2 * rt62[0] + 2 <= t62[1] and t62[1] + rt62[1] + 4 <= t62[2] and t62[2] + rt62[2] + 2 <= t62[0] + 480, (t62, rt62)     # one bus makes the round
S['l62']['size'] = dict(n=1, text=f'one round in 480 min: {rt62[0]} min out, back empty, {rt62[1]} min out, {rt62[2]} min back; the rest is waiting')
S['l64'] = dict(kind='game', chg=[('Game line 800064, towards Svinov, between Na Kopci and Nad Vodárnou', 'stop in: Klimkovice, Hýlov, V Důlkách (as the other way)')],
                chk=[C_('800064', 26, 'stops', [], ['V Důlkách'])])
S['l67'] = dict(kind='stops', tt=True,
                why='The bridge at Vrablovec is open again: towards Křižíkova 67 runs straight from Ludgeřovice, Vrablovec, samoobsluha to Petřkovice, náměstí. Towards Hlučín its '
                    'trips call at Ludgeřovice, Nádražní, then Motel TAXI.',
                chg=[('Game line 800067, towards Křižíkova', 'stop out: Ludgeřovice, Motel Taxi, with the waypoints round it (straight from Vrablovec, samoobsluha to Petřkovice, náměstí)'),
                     ('Towards Hlučín', 'stop out: the first Ludgeřovice, Motel Taxi, before Nádražní (the one after Nádražní stays)'), ('Values and buses', 'unchanged')],
                chk=[C_('800067', 33, 'stops', ['Ludgeřovice, Motel Taxi'], []), C_('800067', 9, 'stops', ['Ludgeřovice, Motel Taxi'], [])])
S['l68'] = dict(kind='game', tt=True, rows_new=[row('l68', 'Šilheřovice, Ricka', K, 80, ['14:39', '13:42', '14:02'], 850)],
                why='68A leaves Šilheřovice, Ricka a minute earlier than before: from 13 Dec the run to Křižíkova takes 33 min, and the bus needs 2 min to turn there.',
                chg=[('Game line 800068 (68A), Šilheřovice, Ricka: it has the values of Křižíkova', 'All off Offset 16 → 18, Also at 53, 76 → 41, 61 (with the values of the game the line needs 4 buses, with these its 3)')],
                chk=[C_('800068', 19, 'offset', '16', '18'), C_('800068', 19, 'also', '53,76', '41,61')])
S['l76'] = dict(kind='game', chg=[('Game line 800076, towards Klimkovice, between U Cihelny and Polanka, střed', 'stop in: Polanka, Horní Polanka')],
                chk=[C_('800076', 16, 'stops', [], ['Horní Polanka'])])
S['l99'] = dict(kind='need', designed={'5304': 'designed, not recorded that day: 33 weekday records on line 99, last 2026-05-21 (line history); seen on 99 on 22 Dec 2026'}, designed_type='Rošero-P First FCLEI CNG / FCLLI Electric', tt=True,
                why='From 13 Dec 99 runs towards Hladnov via Náměstí Republiky, Karolina, Elektra and Stodolní, 4 min longer: every 30 needs 2 buses.',
                chg=[('Game line 800099, towards Hladnov, between Městská nemocnice and Husův sad', 'stops out: Českobratrská, Konzervatoř; stops in: Náměstí Republiky, Karolina, Elektra, Stodolní'),
                     ('Bus in', '5304 (Rošero-P First FCLLI Electric, Garáže Hranečník): 2 buses for 1'), ('Values', 'unchanged')],
                chk=[C_('800099', 12, 'stops', ['Českobratrská', 'Konzervatoř'], ['Náměstí Republiky', 'Karolina', 'Elektra', 'Stodolní']), C_('800099', None, 'convoys', 1, 2)])

# ---- cards with nothing to type whose text gave September facts: the text is corrected, the card keeps its mark (data-hash = the ticked card's)
S['l52'] = dict(kind='text', tt=True)
S['l78'] = dict(kind='text', tt='all', rows_new=[row('l78', 'Hrabová, průmyslová zóna jih', 'Poruba, Opavská', 20, ['15:03'], 910)])
DU, MO = 'Dubina', 'Mošnov, Airport nádraží'
S['l83'] = dict(kind='text', chg=[('Nothing to type', 'every 120, both offsets and the bus stay; only the days of the real trips changed')], rows_new=[
                    dict(fr=DU, to=MO, via=None, every=120, typed=[1], real=['13:02'], says='leaves', fit=dict(text='the trips: Mon 13:32, 19:09; Sat 9:04, 9:19; none on other days')),
                    dict(fr=MO, to=DU, via=None, every=120, typed=[100], real=['14:41'], says='leaves', fit=dict(text='the trips: Mon 15:40, 21:00; Sat 10:55, 11:25; none on other days'))],
                tt_rows=[(DU, MO, 'two trips on Mon, two on Sat', 'Mon 13:32, 19:09', 18), (MO, DU, 'two trips on Mon, two on Sat', 'Mon 15:40, 21:00', 18)])

# sizes on the 15 Dec running times (pattern_need, a turn of at least 2 min)
L2 = dict(lay=2)
S['l33']['size'] = need([R('33', K, 'Přívoz, Oderská', 30, ['15:58'], 960, lay=1), R('33', 'Přívoz, Oderská', K, 30, ['16:13'], 960, lay=1)], 960)
S['l34']['size'] = need([R('34', K, HA, 20, ['14:11'], 880, **L2), R('34', HA, K, 20, ['13:58'], 880, **L2)], 880)
S['l99']['size'] = need([R('99', 'Slezská Ostrava, Hladnov', 'Moravská Ostrava, Městská nemocnice', 30, ['16:20'], 960), R('99', 'Moravská Ostrava, Městská nemocnice', 'Slezská Ostrava, Hladnov', 30, ['16:03'], 960, lay=0)], 960)
S['l46']['size'] = need([R('46', 'Krásné Pole', 'Polanka', 30, ['14:21'], 960), R('46', 'Polanka', 'Krásné Pole', 30, ['14:14'], 960)], 960)
assert S['l46']['size']['n'] == 4, S['l46']['size']
S['l45']['size'] = need([R('45', DP, HB, 20, ['14:12'], 860), R('45', HB, DP, 20, ['15:02'], 860)], 860)
S56B = need([R('56', HA, K, 60, ['14:52'], 840, **L2), R('56', K, HA, 60, ['14:22'], 840, **L2)], 840)        # nothing to type: 1 bus, two turns of 2 min
assert S['l33']['size']['n'] == 2 and S['l34']['size']['n'] == 4 and S['l99']['size']['n'] == 2 and S['l45']['size']['n'] == 5 and S56B['n'] == 1, (S['l33']['size'], S['l34']['size'], S['l99']['size'], S['l45']['size'], S56B)

# the same count of buses on running times that moved by 1 to 2 min: the cards whose timetable facts are read again (56, 68, 52, 34A)
LG, OKD, DK, RI, PA, BO = 'Ludgeřovice, kostel', 'Hlučín, sídliště OKD', 'Hlučín, Darkovičky', 'Šilheřovice, Ricka', 'Šilheřovice, Paseky', 'Hlučín, Bobrovníky'
S['l56']['sizes'] = {'56A': need([R('56', LG, K, 60, ['14:11', '13:49'], 840), R('56', K, LG, 60, ['13:29', '13:42'], 840)], 840), '56B': S56B,
                     '56C': need([R('56', K, OKD, 60, ['13:52'], 840), R('56', OKD, K, 60, ['14:14'], 840)], 840), '56D': need([R('56', K, DK, 60, ['14:07'], 840), R('56', DK, K, 60, ['14:18'], 840)], 840)}
S['l68']['sizes'] = {'68A': need([R('68', RI, K, 80, ['14:39', '13:42', '14:02'], 850, **L2), R('68', K, RI, 80, ['14:37', '13:54', '14:17'], 850, **L2)], 850), '68B': need([R('68', K, PA, 80, ['14:47'], 850), R('68', PA, K, 80, ['14:05'], 850)], 850)}
S['l52']['sizes'] = {'': need([R('52', PA, K, 30, ['14:05'], 840), R('52', K, PA, 30, ['14:07'], 840)], 840)}
S['l34']['sizes'] = {'34A': need([R('34', BO, K, 20, ['14:37'], 880), R('34', K, BO, 20, ['14:41'], 880)], 880)}
assert [z['n'] for c in ('l56', 'l68', 'l52', 'l34') for z in S[c]['sizes'].values()] == [2, 1, 2, 2, 3, 1, 3, 3], [(c, S[c]['sizes']) for c in ('l56', 'l68', 'l52', 'l34')]

# what differs between the card and the game and is NOT to type (../kraj/ostrava_bus_check.py reads it: every other difference must be in chk)
KEEP = dict(
    values=[
        dict(line='800026', why='every 20 with 3 buses, the card every 30 with 2; the timetable has 2 to 3 trips an hour'),
        dict(line='800028', why='no timetable at Václavovice, točna: the bus turns at once, 0 min in the timetable'), dict(line='800022', why='no timetable at most Miloše Sýkory: the bus turns at once, 0 min in the timetable'),
        dict(line='800097', why='no timetable at Petřvald, pošta: the bus turns at once, 0 min in the timetable'), dict(line='800099', why='no timetable at Městská nemocnice: the bus turns at once, 0 min in the timetable'),
        dict(line='800033', why='Oderská a minute later than the card'), dict(line='800044P', why='PZ Dubí a minute earlier than the card (Terminal stop)'), dict(line='800052', why='Křižíkova a minute earlier than the card'),
        dict(line='800096', why='Korýtko a minute earlier than the card (the departure entry has the card\'s value)'),
        dict(line='800035', why='the timetable\'s own minute; the card moved it 3 min to space 35 from 39'), dict(line='800044D', why='a minute after the timetable; the card moved it 4 min to space the branches')],
    stops=[dict(line='800033', extra=['Oderská'], why='Oderská before Čistička odpadních vod on the way in'), dict(line='800056K', extra=['Ludgeřovice, Nádražní', 'Ludgeřovice, kostel'], why='the turning place'),
           dict(line='800050', extra=['Jubilejní kolonie'], why='under To check'), dict(line='800096', extra=['Jubilejní kolonie'], why='under To check'), dict(line='800061', extra=['Vratimovská'], why='under To check'),
           dict(line='800059', extra=['Klimkovice, Požárnická', 'Tylova', 'SPORT ARÉNA'], why='under To check'), dict(line='800059K', extra=['Klimkovice, Požárnická', 'Tylova', 'SPORT ARÉNA'], why='under To check')],
    # bus numbers: what the game has in place of the card's bus
    buses=[dict(line='800026', game='7754', card=''), dict(line='800034', game='', card='7203'), dict(line='800050', game='7254', card='7524'), dict(line='800061', game='7141', card='7196'), dict(line='800099', game='3505', card='5305')])
# stops of the game at which no trip of that direction calls (15 Dec, all day): (game line, card, entries, stop as the export has it, page name, from, to, via)
NOTRIP = [('800027', '27C', [19], 'Hrabová,Žižkovská', 'Hrabová, Žižkovská', 'Proskovice', 'Hrabová, statek', None), ('800028', '28', [14], 'Pekárny', 'Šenov, U Pekárny', H, V, None),
          ('800032P', '32B', [17, 18], 'Přívoz,Hlučínská', 'Přívoz, Hlučínská', K, 'Přívoz, Outlet centrum', 'Hálkova'), ('800045', '45', [16], 'Shopping Park', 'Zábřeh, Shopping Park', DP, HB, None),
          ('800046', '46A', [37], 'Družební', 'Krásné Pole, Družební', 'Polanka', 'Krásné Pole', None), ('800048', '48', [36], 'Hrabová,Žižkovská', 'Hrabová, Žižkovská', 'Hrabová, průmyslová zóna jih', 'Poruba, Opavská', None),
          ('800049', '49B', [147], 'Ostrava,Nová Ves', 'Nová Ves', 'Poruba, Opavská', 'Michálkovice', None), ('800050', '50', [16], 'Jubilejní kolonie', 'Hrabůvka, Jubilejní kolonie', 'Moravská Ostrava, Porážková', 'Nová Bělá, Krmelínská', None),
          ('800059K', '59A', [39], 'Klimkovice,Požárnická', 'Klimkovice, Požárnická', 'Klimkovice, centrum', 'Vítkovice, Mírové náměstí', None), ('800059K', '59A', [60], 'Tylova', 'Tylova', 'Klimkovice, centrum', 'Vítkovice, Mírové náměstí', None),
          ('800059K', '59A', [61], 'SPORT ARÉNA', 'SPORT ARÉNA', 'Klimkovice, centrum', 'Vítkovice, Mírové náměstí', None), ('800059', '59B', [69], 'Klimkovice,Požárnická', 'Klimkovice, Požárnická', 'Svinov, mosty', 'Vítkovice, Mírové náměstí', None),
          ('800059', '59B', [90], 'Tylova', 'Tylova', 'Svinov, mosty', 'Vítkovice, Mírové náměstí', None), ('800059', '59B', [91], 'SPORT ARÉNA', 'SPORT ARÉNA', 'Svinov, mosty', 'Vítkovice, Mírové náměstí', None),
          ('800061', '61', [13], 'Vratimovská', 'Kunčice, Vratimovská', 'Výškovice', H, None), ('800096', '96', [22], 'Jubilejní kolonie', 'Hrabůvka, Jubilejní kolonie', 'Zábřeh, Korýtko', 'Hrabůvka, Poliklinika', None)]
for ln, lab, en, q, pg, fr, to, via in NOTRIP:
    tr = match(str(int(ln[3:6])), fr, to, via); calls = [t for t in tr if any((x == q if q == 'Ostrava,Nová Ves' else q in x) for x in t['stops'])]
    assert tr and not calls, (ln, q, len(tr), len(calls))
KEEP['notrip'] = [dict(line=ln, card=lab, entries=en, stop=pg, to=to) for ln, lab, en, q, pg, fr, to, via in NOTRIP]

# coach 000273, Czech part: Ostrava-Svinov – Olomouc – Brno – Praha – Mladá Boleslav – Hradec Králové – Pardubice, once each way every day, every 480
c1 = next(t for t in coach if t['calls'][0]['stop'].startswith('Ostrava')); c2 = next(t for t in coach if t['calls'][0]['stop'].startswith('Pardubice'))
cr = lambda t: dict(fr=t['calls'][0]['stop'], to=t['calls'][-1]['stop'], every=480, real=t['calls'][0]['dep'], typed=[(P(t['calls'][0]['dep']) - 61) % 480], arr=t['calls'][-1]['arr'], calls=t['calls'])
S['l273'] = dict(kind='new', badge='000273', title='Ostrava, Svinov, nádraží – Olomouc – Brno – Praha – Hradec Králové – Pardubice', rows=[cr(c1), cr(c2)])
r1, r2 = S['l273']['rows']; rt1 = P(r1['arr']) - P(r1['real']); rt2 = P(r2['arr']) - P(r2['real'])
S['l273']['size'] = dict(zip(('n', 'round', 'waits'), T.pattern_need([dict(every=480, real=[P(r1['real']) % 480]), dict(every=480, real=[P(r2['real']) % 480])], [rt1, rt2], [3, 3], 960)))
S['l273']['size']['runtimes'] = [rt1, rt2]

state = dict(network_date=D, jdf='CIS JŘ JDF_bus.zip of 11 Dec 2026, versions valid 13 Dec 2026 – 3 Jul 2027', vehicle_day='2026-09-30', save='2026-12-22',
             cards=S, keep=KEEP, line_class=cls)
json.dump(state, open(os.path.join(ROOT, 'states', D + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for cid, s in S.items():
    if s.get('size'): print(cid, 'size', s['size'])
    for x in s.get('rows_new', []): print(cid, 'row', x['fr'], '->', x['to'], x['via'] or '', x['every'], x['typed'], x['fit']['text'])
print('56B', S56B); print('coach', [[c['stop'], c['arr'], c['dep']] for t in coach for c in t['calls']])
print('not every workday:', {L: x['not_every_workday'] for L, x in cls.items() if x['not_every_workday']})

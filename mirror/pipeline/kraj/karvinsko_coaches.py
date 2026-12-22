"""The coaches of Karvinsko · Orlovsko · Havířovsko: the long-distance and international coaches whose end away from Praha is Ostrava or Karviná
-> data/karvinsko_coaches.json {cards: {card id: card}, left, point} for adapters/karvinsko.py, karvinsko_spec.py, hko_buses.py and hko_check.py.
python3 -I kraj/karvinsko_coaches.py   (22 Dec 2026, on the model of brno_bus_coaches.py)

Reader (from brno_bus_coaches.py): CIS JŘ bus export of 11 Dec 2026, the version valid on the day; stops in timetable order with their state code, so a stop
abroad is never taken for a Czech one; customs points are not stops; a trip is placed on the day of its first Czech call. Coach rule (owner, 11 Dec 2026):
every coach with more than one stop in Czechia is on a sheet. Cards: two rows, there and back between the first and the last Czech stop, set by hand in CARDS; the
script proves that every slot is a real minute of Tuesday 15 Dec 2026 and that no real coach of that day is left out, and counts the coaches from the round (waits of
at least 5 min). A coach that does not run on a Tuesday is LEFT, one with a card on another page is a POINT.
Vehicles: data/karvinsko_coaches.txt (seznam-autobusu.cz: the line's records, else coaches of its operator), one coach on one line; a place without either gets a
chosen one (PICK). Pak objects: only ones the game has, the coach's own or the nearest."""
import collections, csv, datetime as dt, html, io, json, os, re, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
E = lambda s: html.escape(str(s), quote=True)
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
ZIPS = {x: zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', x, 'JDF_bus.zip')) for x in ('2026-12-11',)}
HOL = {dt.date(2026, 12, 24), dt.date(2026, 12, 25), dt.date(2026, 12, 26), dt.date(2027, 1, 1)}
_S = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']
COACH = [l for n in ('karvinsko', 'ostrava-bus') for l in _S[n]['lines'] if l['cls'] == 'long']
WANT = {k for l in COACH for k in l['lic']}
def rows(b_): return list(csv.reader(io.StringIO(b_.decode('cp1250', 'replace').replace(';\r\n', '\n').replace(';\n', '\n'))))
def d8(s):
    try: return dt.date(int(s[4:8]), int(s[2:4]), int(s[:2]))
    except Exception: return None
VER = collections.defaultdict(list); JOIN = {}; RESTR = {}     # (licence, trip, stop) -> {'(' alighting only, ')' boarding only} (JDF fixed codes 21 / 22)
for x, n in [(x, n) for x, z_ in ZIPS.items() for n in z_.namelist()]:
    try: i = zipfile.ZipFile(io.BytesIO(ZIPS[x].read(n)))
    except zipfile.BadZipFile: continue
    F = {x.lower(): x for x in i.namelist()}
    if 'linky.txt' not in F: continue
    for L in rows(i.read(F['linky.txt'])):
        if L and L[0] in WANT:
            ds = [x for x in (d8(c) for c in L[3:] if len(c) == 8 and c.isdigit()) if x and 2000 < x.year < 2100]
            if len(ds) >= 2: VER[L[0]].append((ds[0], ds[1], n, L[1]))
def version(lic, day):
    ok = [v for v in VER.get(lic, []) if v[0] <= day <= v[1]]
    ok.sort(key=lambda v: (-v[0].toordinal(), v[1].toordinal())); return ok[0] if ok else None
def mins(s): return int(s[:2]) * 60 + int(s[2:]) if len(s) == 4 and s.isdigit() else None
def trips(lic, day):
    v = version(lic, day)
    if not v: return None, []
    i = zipfile.ZipFile(io.BytesIO(ZIPS['2026-12-11'].read(v[2]))); F = {x.lower(): x for x in i.namelist()}; g = lambda k: rows(i.read(F[k])) if k in F else []
    zst = {r[0]: (','.join(x for x in r[1:4] if x), r[5] if len(r) > 5 else '', r[4] if len(r) > 4 else '') for r in g('zastavky.txt')}
    pk = {r[0]: r[1] for r in g('pevnykod.txt') if len(r) > 1}
    for r in g('navaznosti.txt'):                        # M = the same coach runs on, "bez přestupu"
        m = re.search(r'spoj (\d+) linky (\d+) .*bez přestupu', ' '.join(r)) if r and r[0] == 'M' else None
        if m: JOIN[(lic, int(r[2]))] = (m.group(2), int(m.group(1)))
    ck = collections.defaultdict(list)
    for r in g('caskody.txt'):
        if len(r) > 6: ck[r[1]].append((r[4], d8(r[5]), d8(r[6]) or d8(r[5])))
    def runs(sp):
        days = [pk.get(x, '') for x in sp[2:12] if x]; days = [x for x in days if x and (x in ('X', '+') or x in '1234567')]
        ok = not days or ('X' in days and day.isoweekday() <= 5 and day not in HOL) or ('+' in days and (day.isoweekday() == 7 or day in HOL)) or str(day.isoweekday()) in days
        T = ck.get(sp[1], []); inr = lambda t: t[1] and t[2] and t[1] <= day <= t[2]
        if any(t[0] == '3' for t in T): return any(inr(t) for t in T if t[0] == '3')
        if any(inr(t) for t in T if t[0] == '2'): return True
        if any(t[0] == '1' for t in T) and not any(inr(t) for t in T if t[0] == '1'): return False
        return ok and not any(inr(t) for t in T if t[0] == '4')
    go = {sp[1]: sp for sp in g('spoje.txt') if len(sp) > 2 and runs(sp)}
    call = collections.defaultdict(list)
    for r in g('zasspoje.txt'):
        if len(r) < 9 or r[1] not in go: continue
        ia, idp = (10, 11) if len(r) >= 15 else (9, 10) if len(r) >= 12 else (8, 9)     # as the tram lib reads JDF 1.8 / 1.10 / 1.11
        a_, d_ = mins(r[ia]) if ia < len(r) else None, mins(r[idp]) if idp < len(r) else None
        if (a_ is None and d_ is None) or r[3] not in zst: continue
        call[r[1]].append((int(r[2]), zst[r[3]][0], a_ if a_ is not None else d_, d_ if d_ is not None else a_, zst[r[3]][1], zst[r[3]][2])); RESTR[(lic, r[1], zst[r[3]][0])] = {pk.get(c, '') for c in r[6:9] if c} & {'(', ')'}
    out = []
    for sp, vv in call.items():
        vv.sort(key=lambda x: x[0] if int(sp) % 2 else -x[0])
        out.append(dict(sp=int(sp), raw=[(s, a, dpt) for _, s, a, dpt, _, _ in vv], cc={s: (c, o) for _, s, _, _, c, o in vv}))
    return v, out
def mono(raw):
    """times of a run of stops, running on past midnight (only over Czech stops: abroad the timetable gives local times)"""
    back = lambda r: sum(1 for x, y in zip(r, r[1:]) if y[1] < x[2])
    if back(raw[::-1]) < back(raw): raw = raw[::-1]          # the timetable's stop order and the direction of the trip disagree
    seq = []; off = 0; last = None
    for s, a, dpt in raw:
        if last is not None and a + off < last: off += 1440
        ta = a + off; td = dpt + off
        if td < ta: td += 1440; off += 1440
        seq.append((s, ta, td)); last = td
    return seq
NOTCZ = ('Dubno', 'Krakovec')     # the plan's Czech-stop list (cr-plan 07_structure czstops) takes these Ukrainian stops for Czech ones
def czech(s, line):
    if re.search(r'\b(CLO|ZOLL)\b', s) or s.startswith(NOTCZ): return False
    if not line.get('xborder'): return True
    return any(s.startswith(t) and (not p or p in s) and (not n or n in s) for t, p, n in line['cz'])
def nice(s):
    s = re.sub(r',(?=\S)', ', ', s.replace(',,', ','))
    for a, b_ in (('aut.nádr.', 'autobusové nádraží'), ('aut. nádr.', 'autobusové nádraží'), ('aut.st.', 'autobusové stanoviště'), ('hl.nádr.', 'hlavní nádraží'), ('Mor.Ostrava', 'Moravská Ostrava'),
                  ('n.Vlt.', 'nad Vltavou'), ('n.Sáz.', 'nad Sázavou'), ('n.Doubr.', 'nad Doubravou'), ('n.Nisou', 'nad Nisou'), ('n.Moravicí', 'nad Moravicí'), ('n.Svit.', 'nad Svitavou'),
                  ('rozc.k žel.st.0.4', 'rozcestí k železniční stanici'), ('žel.st.', 'železniční stanice'), ('žel.zast.', 'železniční zastávka'), ('Fakultní nem.', 'Fakultní nemocnice'), ('křiž.', 'křižovatka'), ('rozc.', 'rozcestí'),
                  ('třída hotel', 'třída, hotel'), ('tř.hotel', 'třída, hotel'), ('tř.', 'třída '), ('sídl.', 'sídliště'), ('nám.', 'náměstí'), ('Hlinsko, nádr.', 'Hlinsko, nádraží')):
        s = s.replace(a, b_)
    return re.sub(r'\s+', ' ', s).strip()
def cz_of(t, line):
    """the Czech calls of a trip: by the stop's state code where the timetable gives one (JDF 1.11), else the plan's list"""
    def ok(s):
        if re.search(r'\b(CLO|ZOLL)\b', s) or s.startswith(NOTCZ): return False    # customs points (the timetable's fixed code 23 is on them, not on "st.hr." stops)
        c = t['cc'].get(s, ('', ''))[0]
        return c == 'CZ' if c else czech(s, line)
    return [x for x in t['raw'] if ok(x[0])]
STARTS = [dt.date(2026, 12, 11) + dt.timedelta(k) for k in range(11)]           # first-stop days that can reach them (and 14-20 Dec; Odesa – Brno takes two nights)
def cz_off(t, line):
    """days from the trip's first stop to its first Czech call"""
    raw = t['raw']; back = lambda r: sum(1 for x, y in zip(r, r[1:]) if y[1] < x[2])
    if back(raw[::-1]) < back(raw): raw = raw[::-1]          # as mono(): the trip's own direction
    cz = {s for s, _, _ in cz_of(t, line)}; off = 0; last = None
    for s, a, dpt in raw:
        if last is not None and a < last - 180: off += 1
        if s in cz: return off
        if dpt < a - 180: off += 1                             # leaves that stop after midnight
        last = dpt
    return off
_TR = {}
def czech_trips(lic, line):
    """[(Czech day, trip)] of every trip with two Czech calls, over the first-stop days STARTS"""
    if lic not in _TR:
        _TR[lic] = [(d + dt.timedelta(cz_off(t, line)), t) for d in STARTS for t in trips(lic, d)[1] if len(cz_of(t, line)) >= 2]
    return _TR[lic]
# ---------------------------------------------------------------------------- the cards
# A = the way out of the first end named, Z = the way back; the slots are real minutes of Tuesday 15 Dec 2026. Every 480 with the real departures: each of
# these coaches runs once or twice a day each way. ride: the timetable's own note on rides within Czechia ('' = it allows them or says nothing).
NORIDE = 'Its timetable forbids rides within Czechia, so between two stops here nobody really rides it.'
CARDS = [
    dict(lic='870107', label='107', a='Brno', z='Ostrava', every=180, A=['12:40'], Z=['15:10'], op='RETROBUS', route='Karviná – Ostrava – Olomouc – Brno', lay=12,
         lead='every 3 hours, at the minutes of the 12:40 from Brno and the 15:10 from Ostrava.', free=True,
         fit=('real coaches on workdays: 10:10 (to Olomouc), 12:40 and 15:42', 'real coaches on workdays: 7:15, 8:20 and 15:10 (to Prostějov)'), days='workdays, and Sundays at other times'),
    dict(lic='000033', label='033', a='Brno', z='Plzeň', A=['4:30'], Z=['17:30'], op='TRANSTEMPO', route='Kyjev – Kraków – Praha – Köln', ride=NORIDE),
    dict(lic='000075', label='075', a='Ostrava', z='Plzeň', A=['4:50'], Z=['19:10'], op='LIONTOUR', route='Oděsa – Praha – Frankfurt nad Mohanem', ride=NORIDE),
    dict(lic='000109', label='109', a='Ostrava', z='Ostrov', A=['9:45'], Z=['15:48'], op='FlixBus', route='Ostrava – Praha – Karlovy Vary – Berlin'),
    dict(lic='000112', label='112', a='Ostrava', z='Kralupy', A=['1:40'], Z=['12:30'], op='NIKOLO', route='Kralupy nad Vltavou – Praha – Lvov – Zališčyky', ride=NORIDE),
    dict(lic='000138', label='138', a='Ostrava', z='Praha', A=['14:30'], Z=['12:30'], op='Shmahliuchenko', route='Bilhorod-Dnistrovskyj – Oděsa – Praha', ride=NORIDE),
    dict(lic='000167', label='167', a='Ostrava', z='Praha', A=['8:40'], Z=['14:30'], op='NIKOLO CZ', route='Záporoží – Lvov – Praha', ride=NORIDE),
    dict(lic='000191', label='191', a='Ostrava', z='Praha', A=['1:10'], Z=['6:00'], op='AGAT B.U.H.', route='Charkov – Kyjev – Warszawa – Praha', ride=NORIDE),
    dict(lic='000249', label='249', a='Ostrava', z='Brno', A=['1:55'], Z=['2:00'], op='STUDENT AGENCY (RegioJet)', route='Ostrava – Brno – Wien'),
    dict(lic='000281', label='281', a='Ostrava', z='Brno', A=['18:40'], Z=['23:45'], op='LIONTOUR', route='Charkov – Lvov – Brno', ride=NORIDE),
    dict(lic='000287', label='287', a='Ostrava', z='Praha', A=['16:30'], Z=['22:10'], op='NIKOLO CZ', route='Charkov – Kyjev – Praha', ride=NORIDE),
    dict(lic='000316', label='316', a='Ostrava', z='Brno', A=['6:05', '11:30'], Z=['15:05', '20:05'], op='FlixBus', route='Ostrava – Brno – Wien',
         tail='The other coaches of 316 (Brno – Wien) stop in Czechia only at Brno.'),
    dict(lic='000414', label='414', a='Ostrava', z='Praha', A=['2:30', '9:30'], Z=['10:00', '20:00'], op='TTBUS', route='Kyjev – Kraków – Praha', ride=NORIDE),
    dict(lic='000419', label='419', a='Ostrava', z='Plzeň', A=['8:15'], Z=['7:30'], op='KATAPAS', route='Plzeň – Praha – Lvov – Pokrovsk', ride=NORIDE),
    dict(lic='000447', label='447', a='Ostrava', z='Praha', A=['15:45'], Z=['7:55'], op='Terletskyi', route='Charkov – Kyjev – Kraków – Praha'),
    dict(lic='000510', label='510', a='Ostrava', z='Praha', A=['4:55'], Z=['13:10'], op='Avtoexpress', route='Černihiv – Kyjev – Praha', ride=NORIDE),
]
LEFT = {'000023': ('Praha – Brno – Ostrava – Minsk', 'no coach on a Tuesday; it runs from Ostrava on Wednesday and Saturday and from Praha on Thursday and Sunday'),
        '910145': ('Ostrava – Bruntál – Malá Morávka – Loučná nad Desnou', 'its timetable ended on 12 Dec 2026')}
POINT = {'000273': ('Charkov – Praha – Pardubice', 'Ostrava buses')}
LAY = 5                                                        # the least wait at an end, min
WD = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
WEEK = [dt.date(2026, 12, 14) + dt.timedelta(k) for k in range(7)]; TUE = dt.date(2026, 12, 15)
mn = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
def andlist(xs): xs = list(xs); return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]
def days_text(ds): ds = sorted(ds); return 'every day' if len(ds) == 7 else andlist(WD[d] for d in ds)
LINE = {l['lic'][0]: l for l in COACH}
LINE['000191'] = dict(LINE['000191'], op='AGAT B.U.H.')      # the carrier of the licence in the timetable; the list has the second one (checked for all 16 lines, 22 Dec 2026)

# ---- the coaches: data/karvinsko_coaches.txt (its head names the columns), else a plain one the game has
REC = collections.defaultdict(list)
for r in open(os.path.join(HERE, 'data', 'karvinsko_coaches.txt'), encoding='utf-8'):
    if r.startswith('#') or not r.strip(): continue
    lic, plate, how, n, last, typ, ln, op, paint, pak, own, page = r.rstrip('\n').split('|'); assert how in ('line', 'fleet') and own in '=~'
    REC[lic].append(dict(plate=plate, how=how, n=int(n or 0), last=last, type=typ, len=ln, op=op, paint=paint, pak=pak, near=own == '~', page=page))
_pl = [c['plate'] for v in REC.values() for c in v]; assert len(_pl) == len(set(_pl)), 'a coach on two lines'
TOURISMO = dict(type='Mercedes-Benz Tourismo 15 RHD', len='12.1 m', paint='bílá', pak='VZ-DPPraha-Tourismo_15_RHD-bila'); LIONS = dict(type='MAN RHC 444 Lion’s Coach L', len='13.9 m', paint='bílá', pak='VZ-ODIS-Lions_Coach_L-bila')
TOURLINER = dict(type='Neoplan N 2216/3 SHDL Tourliner', len='13.9 m', paint='bílá', pak='VZ-IDZK-Tourliner_N2216_3_SHDL-bila'); SETRA = dict(type='Setra S 415 GT-HD', len='12.2 m', paint='stříbrná metalíza', pak='VZ-IDZK-Setra_S_415_GT_HD-stribrnametaliza')
FLIX = dict(type='Mercedes-Benz Tourismo RHD M/2', len='13 m', paint='FlixBus, zelená s černou střechou', pak='VZ-FlixBus-Tourismo_RHD_M2-flixbuszelena'); RJET = dict(type='Irizar i8 15M', len='15 m', paint='Regiojet, žlutá', pak='VZ-RegioJet-Irizar_i8-zluta')
ORANGE = dict(type='MAN RHC 444 Lion’s Coach', len='12 m', paint='oranžová', pak='VZ-IDZK-Lions_Coach-autokaremoranzova')
NONE = 'no record of this line'
PICK = {   # licence -> (the coach chosen where there is no recorded one or none left, why)
    '000033': (ORANGE, 'one more orange coach'), '000075': (LIONS, NONE + ', so a plain white coach'), '000138': (SETRA, 'the last records are from 2024 and those Setras are sold, so another Setra'),
    '000191': (TOURLINER, NONE + ', so a plain white coach'), '000249': (RJET, NONE + ', so a usual RegioJet coach'), '000281': (LIONS, NONE + ', so a plain white coach'),
    '000316': (FLIX, 'the only record is from 2022, so the FlixBus coach recorded on 109'), '000419': (TOURISMO, NONE + ', so a plain white coach'), '000447': (SETRA, NONE + ', so a plain silver coach'), '000510': (TOURLINER, NONE + ', so a plain white coach')}

def ref(c):
    """per direction (A out of the first end, Z back): Tuesday's trips between the two ends, their stops and run, the weekdays of every departure"""
    out = {}
    CT = [(d, [(nice(s), a, dp) for s, a, dp in mono(cz_of(t, LINE[c['lic']]))]) for d, t in czech_trips(c['lic'], LINE[c['lic']])]
    for k, (fr, to) in (('A', (c['a'], c['z'])), ('Z', (c['z'], c['a']))):
        mine = [(d, x) for d, x in CT if x[0][0].startswith(fr) and x[-1][0].startswith(to) and d in WEEK]
        tue = {x[0][2] % 1440: x for d, x in mine if d == TUE}; assert tue, (c['lic'], k, 'no trip on Tuesday')
        for m in map(mn, c[k]): assert c.get('free') or m in tue, (c['lic'], k, hm(m), 'is no real departure')
        use = [tue[mn(m)] for m in c[k]] if not c.get('free') else [max(tue.values(), key=len)]; wk = collections.defaultdict(set)
        for d, x in mine: wk[x[0][2] % 1440].add(d.weekday())
        out[k] = dict(fr=use[0][0][0], to=use[0][-1][0], stops=[s for s, _, _ in use[0]], run=max(x[-1][1] - x[0][2] for x in use) if not c.get('free') else round(sum(x[-1][1] - x[0][2] for x in tue.values()) / len(tue)), deps=sorted(tue), week=wk)
        assert all([s for s, _, _ in x] == out[k]['stops'] for x in use), (c['lic'], k, 'two roads')
        assert c.get('free') or out[k]['deps'] == sorted(map(mn, c[k])), (c['lic'], k, 'a real coach is not typed', [hm(m) for m in out[k]['deps']])
    return out
def fleet(P, sa, sz, ra, rz, lay):
    """coaches of a repeating pattern: each takes the next free slot at least lay min after it came in; (coaches, the waits at each end)"""
    ev = sorted([(m + k * P, e) for e, sl in (('A', sa), ('Z', sz)) for m in sl for k in range(20 * 1440 // P)]); at = {'A': [], 'Z': []}; n = 0; w = {'A': [], 'Z': []}
    for tm, e in ev:
        ok = sorted(x for x in at[e] if x + lay <= tm)
        if ok: at[e].remove(ok[0]); w[e].append((tm, tm - ok[0]))
        else: n += 1
        at['Z' if e == 'A' else 'A'].append(tm + (ra if e == 'A' else rz))
    tot = len(sa) * ra + len(sz) * rz + sum(x for v in w.values() for t, x in v if 10 * 1440 <= t < 10 * 1440 + P); assert tot == n * P, (tot, n, P)
    return n, {e: sorted({x for t, x in v if t > 10 * 1440}) for e, v in w.items()}
def cards():
    OUT = {}
    for c in CARDS:
        P = c.get('every', 480); r = ref(c); a, z = r['A'], r['Z']; assert (a['fr'], a['to']) == (z['to'], z['fr']), (c['lic'], a, z)
        need, waits = fleet(P, [mn(x) % P for x in c['A']], [mn(x) % P for x in c['Z']], a['run'], z['run'], c.get('lay', LAY)); town = lambda s: s.split(',')[0]; pl = f'{need} coach{"es" if need > 1 else ""}'
        n = len(c['A']); per = f'{n} real coach{"es" if n > 1 else ""} a day each way'; da, dz = (set.union(*r[k]['week'].values()) for k in 'AZ')
        days = c.get('days') or (days_text(da) if da == dz else f'from {town(a["fr"])} on {days_text(da)}, from {town(z["fr"])} on {days_text(dz)}')
        lead = c.get('lead') or f'every 8 hours at the real minutes, so one departure in three is a real one.'
        note = f'<p class="lnote"><b>1 Simutrans line:</b> {E(lead)} ' + ('' if c.get('free') else f'{per}, {E(days)}. ') + E(f'{c["route"]}: the part in Czechia.') + (f' {E(c["tail"])}' if c.get('tail') else '') + (f' {E(c["ride"])}' if c.get('ride') else '') + '</p>'
        rows_ = ''; typed = {}
        for i, k in enumerate('AZ'):
            g = r[k]; off = sorted((mn(m) - 61) % P for m in c[k]); typed[k] = off; assert len(set(off)) == len(off) <= 8
            cell = lambda o: f'<span class="sv">{o}</span><small class="real">{" · ".join(hm(t) for t in sorted((o + 61 + q * P) % 1440 for q in range(1440 // P)))}</small>'
            fit = c['fit'][i] if c.get('fit') else f'real on a Tuesday: {andlist(hm(m) for m in g["deps"])}'
            rows_ += (f'<tr><td>{E(g["fr"])} <span class="arr">→ {E(g["to"])}</span></td><td class="n sv">{P}</td><td class="n">{cell(off[0])}</td><td>{" ".join(cell(o) for o in off[1:]) or "–"}</td><td class="fit">{E(fit)}; {g["run"]} min</td></tr>')
        seq = a['stops'][:-1] + z['stops'][:-1]; na = len(a['stops']) - 1; li = ''.join(f'<li>{"<b>" + E(s) + "</b>" if i in (0, na) else E(s)}</li>' for i, s in enumerate(seq))
        body = (note + f'<div class="sched"><h4>Simutrans line {E(c["label"])} · every {P} min · {pl}</h4><div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{rows_}</tbody></table></div>'
                + f'<p class="need">Waits at the ends: {E(a["fr"])} {", ".join(map(str, waits["A"]))} min; {E(a["to"])} {", ".join(map(str, waits["Z"]))} min.</p>'
                + f'<div class="stops"><h5>Stops to build, in order ({len(seq)}) · bold = timed</h5><ol>{li}</ol><p>Then {E(a["fr"])} again, stop 1.</p></div></div>')
        # ---- vehicles: recorded on the line, then the operator's own, then chosen ones
        rec = sorted(REC.get(c['lic'], []), key=lambda x: (x['how'] != 'line', -x['n'])); v = []
        for x in rec[:need]:
            seen = x['how'] == 'line'; tm = f'recorded on {c["label"]} {x["n"]} time{"s" if x["n"] != 1 else ""} since 1 Sep 2026, last on {x["last"]}' if x['n'] else f'recorded on {c["label"]}, last on {x["last"]}'
            v.append(dict(num=x['plate'], type=x['type'], len=x['len'], paint=x['paint'], operator=x['op'], garage='', src='seen' if seen else 'chosen', pak=x['pak'], near=x['near'], why=tm if seen else f'chosen: a coach of {x["op"]}, not recorded on this line'))
        for k in range(len(v), need): b_, why = PICK[c['lic']]; v.append(dict(num=f'{c["label"]} coach {k + 1}', type=b_['type'], len=b_['len'], paint=b_['paint'], operator=c['op'].split(' (')[0], garage='', src='chosen', pak=b_['pak'], near=False, why=f'chosen, not recorded: {why}'))
        OUT['c-' + c['label']] = dict(lic=c['lic'], label=c['label'], title=f'{a["fr"]} – {a["to"]}', sub=f'{LINE[c["lic"]]["op"] or c["op"]} · licence {c["lic"]} · {c["route"]}', need=need, body=body, every=P, lay=c.get('lay', LAY), days=days,
                                      ends=[a['fr'], a['to']], deps=[c['A'], c['Z']], real=[[hm(m) for m in r[k]['deps']] for k in 'AZ'], typed=[typed['A'], typed['Z']], rt=[a['run'], z['run']], waits=waits, stops=[a['stops'], z['stops']], vehicles=v,
                                      spare=[x['plate'] for x in rec[need:]])
    return OUT
if __name__ == '__main__':
    OUT = cards(); seen = [x['num'] for c in OUT.values() for x in c['vehicles']]; assert len(seen) == len(set(seen))
    miss = {l['lic'][0] for l in COACH} - {c['lic'] for c in OUT.values()} - set(LEFT) - set(POINT); assert not miss, ('coach of the plan without a decision', miss)
    json.dump(dict(cards=OUT, left=[[k, *v] for k, v in LEFT.items()], point=[[k, *v] for k, v in POINT.items()]), open(os.path.join(HERE, 'data', 'karvinsko_coaches.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for k, x in OUT.items():
        print(x['label'], x['title'], '| every', x['every'], x['typed'], '| real', x['real'], '| run', x['rt'], '| waits', x['waits'], '| need', x['need'], '|', x['days'], '|', [v['num'] + (' (chosen)' if v['src'] == 'chosen' else '') for v in x['vehicles']], 'spare', x['spare'])
    print(len(OUT), 'cards,', sum(x['need'] for x in OUT.values()), 'coaches')

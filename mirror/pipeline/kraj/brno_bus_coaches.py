"""The coaches of "Brno: buses" -> data/brno-bus_coaches.json {licence: card} for adapters/brno-bus.py, and data/brno-bus_coaches_decisions.json
(each coach the plan puts here: a card, or left out with the reason).   python3 -I kraj/brno_bus_coaches.py   (18 Dec 2026)

Reader and interval rule copied from praha-bus_coaches.py (CIS JŘ bus export of 11 Dec 2026, the version valid on the day; stops in timetable
order with their state code, so a stop abroad is never taken for a Czech one; customs points are not stops; a trip is placed on the day of its
first Czech call; the interval is the one the real departures have: every real departure exact on a slot, at most 8 slots, fewest typed
departures with no coach, then fewest slots, then the longer interval, at most 480). Coach rule (owner, 11 Dec 2026): every coach with more
than one stop in Czechia is on a sheet; here the coaches the plan gives this page (their end away from Praha is Brno, or a JMK licence),
plus 000446 (Jablonec nad Nisou - Oděsa, Brno stop; coordinator, 18 Dec 2026). The Simutrans line runs between the first and last Czech stop
of the most common trip each way, every stop of the longest such trip in between. Day: Tue 15 Dec 2026, else the nearest day it runs (to
Mon 21 Dec). Coaches: none recorded on the JMK records of 1-18 Dec; each place is a designed coach of the operator, its type to be read.
Plan corrections: 101 has no Brno stop on Tue 15 Dec (Praha - Třebíč): Vysočina. 802 has no trip on a Tuesday: left out.
"""
import collections, csv, datetime as dt, io, json, math, os, re, sys, zipfile, html
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
E = lambda s: html.escape(str(s), quote=True)
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
Z = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-11', 'JDF_bus.zip'))
ST = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']['brno-bus']
COACH = [l for l in ST['lines'] if l['cls'] == 'long'] + [dict(no='446', lic=['000446'], op='', name='Jablonec nad Nisou - Oděsa', xborder=True, cz=[])]
WANT = {k for l in COACH for k in l['lic']}
def rows(b_): return list(csv.reader(io.StringIO(b_.decode('cp1250', 'replace').replace(';\r\n', '\n').replace(';\n', '\n'))))
def d8(s):
    try: return dt.date(int(s[4:8]), int(s[2:4]), int(s[:2]))
    except Exception: return None
VER = collections.defaultdict(list); RESTR = {}     # (licence, trip, stop) -> {'(' alighting only, ')' boarding only} (JDF fixed codes 21 / 22)
for n in Z.namelist():
    try: i = zipfile.ZipFile(io.BytesIO(Z.read(n)))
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
    i = zipfile.ZipFile(io.BytesIO(Z.read(v[2]))); F = {x.lower(): x for x in i.namelist()}; g = lambda k: rows(i.read(F[k])) if k in F else []
    zst = {r[0]: (','.join(x for x in r[1:4] if x), r[5] if len(r) > 5 else '', r[4] if len(r) > 4 else '') for r in g('zastavky.txt')}
    pk = {r[0]: r[1] for r in g('pevnykod.txt') if len(r) > 1}
    ck = collections.defaultdict(list)
    for r in g('caskody.txt'):
        if len(r) > 6: ck[r[1]].append((r[4], d8(r[5]), d8(r[6]) or d8(r[5])))
    def runs(sp):
        days = [pk.get(x, '') for x in sp[2:12] if x]; days = [x for x in days if x and (x in ('X', '+') or x in '1234567')]
        ok = not days or ('X' in days and day.isoweekday() <= 5) or str(day.isoweekday()) in days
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
    for a, b_ in (('ÚAN', 'ÚAN'), ('aut.nádr.', 'autobusové nádraží'), ('hl.nádr.', 'hlavní nádraží'), ('Mor.Ostrava', 'Moravská Ostrava'), ('n.Vlt.', 'nad Vltavou'),
                  ('žel.st.', 'železniční stanice'), ('aut.nád', 'autobusové nádraží'), ('tř.', 'třída '), ('nám.', 'náměstí')):
        s = s.replace(a, b_)
    return re.sub(r'\s+', ' ', s).strip()
ALL = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']
OK = {o: i for i, s in ALL.items() for o in s['ok']}
def sheet_of(okr):
    i = OK.get(okr) or ('zdarsko' if okr == 'ZR' else 'sumpersko-jesenicko' if okr == 'SU' else None)
    return {'ostrava-bus': 'karvinsko'}.get(i, i)
def cz_of(t, line):
    """the Czech calls of a trip: by the stop's state code where the timetable gives one (JDF 1.11), else the plan's list"""
    def ok(s):
        if re.search(r'\b(CLO|ZOLL)\b', s) or s.startswith(NOTCZ): return False    # customs points (the timetable's fixed code 23 is on them, not on "st.hr." stops)
        c = t['cc'].get(s, ('', ''))[0]
        return c == 'CZ' if c else czech(s, line)
    return [x for x in t['raw'] if ok(x[0])]
DAYS = [dt.date(2026, 12, 15) + dt.timedelta(k) for k in range(7)]             # Czech days looked at, from Tue 15 Dec
STARTS = [dt.date(2026, 12, 13) + dt.timedelta(k) for k in range(9)]            # first-stop days that can reach them (and 14-20 Dec)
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
OUT = {}; DEC = []
PRAHA = lambda s, t: t['cc'].get(s, ('', ''))[1] == 'AB' or s.startswith('Praha')
DIV = [480, 360, 288, 240, 180, 160, 144, 120, 96, 90, 80, 72, 60]
def pick(deps):
    """the interval the real trips have: every real departure exact on a slot, at most 8 slots, fewest typed departures with no coach,
    then fewest slots, then the longer interval (at most 480)"""
    best = None
    for I in DIV:
        sl = sorted({(d - 61) % I for d in deps})
        if len(sl) > 8: continue
        key = (len(sl) * 1440 // I - len(deps), len(sl), -I)
        if best is None or key < best[0]: best = (key, I, sl)
    return best[1], best[2]

LEFT = {'172101': 'no Brno stop on Tue 15 Dec (Praha – Třebíč only): goes to Vysočina',
        '800802': 'no trip on a Tuesday (it runs at weekends): left out'}
for line in COACH:
    lic = line['lic'][0]; base = dict(lic=lic, no=line['no'], name=line['name'] or (VER.get(lic) or [[0, 0, 0, '']])[0][3], op=line['op'])
    if lic in LEFT: DEC.append(dict(base, decision='left out', why=LEFT[lic])); continue
    ALLCT = czech_trips(lic, line)
    vends = lambda t: frozenset((nice(cz_of(t, line)[0][0]).split(',')[0], nice(cz_of(t, line)[-1][0]).split(',')[0]))    # by town: one coach line may end at two stops of a town
    V = collections.Counter(vends(t) for d_, t in ALLCT if d_ in DAYS)
    brno = sorted((v for v in V if any(x.startswith('Brno') for x in v)), key=lambda v: -V[v])
    oth = [v for v in V if v not in brno]
    if oth: DEC.append(dict(base, decision='other sheet', why='its trips between ' + '; '.join(' – '.join(sorted(v)) for v in oth) + ' have no Brno stop'))
    if not brno: DEC.append(dict(base, decision='left out', why='no trip with a Brno stop on 15–21 Dec')); continue
    for vi, vv in enumerate(brno):
      info = dict(base); CT = [(d_, t) for d_, t in ALLCT if vends(t) == vv]; dirs = {}
      if True:
        for day in DAYS:
            for cday, t in CT:
                if cday != day: continue
                k = t['sp'] % 2; cz = cz_of(t, line)
                if k in dirs and dirs[k][0] != day: continue
                dirs.setdefault(k, (day, []))[1].append((t, mono(cz)))
            if len(dirs) == 2: break
        if len(dirs) < 2:
            info.update(decision='left out', why='no trip with two Czech stops both ways on Tue 15 – Mon 21 Dec 2026'); DEC.append(info); continue
        legs = []
        for k, (day, L) in sorted(dirs.items()):
            ends = collections.Counter((c[0][0], c[-1][0]) for _, c in L).most_common(1)[0][0]
            mine = [c for _, c in L if (c[0][0], c[-1][0]) == ends]
            legs.append(dict(day=day, fr=nice(ends[0]), to=nice(ends[1]), stops=[nice(s) for s, _, _ in max(mine, key=len)],
                             deps=sorted({c[0][2] % 1440 for c in mine}), rt=round(sum(c[-1][1] - c[0][2] for c in mine) / len(mine)),
                             other=[c for _, c in L if (c[0][0], c[-1][0]) != ends]))
        a, z = legs
        if (a['fr'], a['to']) != (z['to'], z['fr']): info['ends_differ'] = f'{a["fr"]} → {a["to"]}, {z["fr"]} → {z["to"]}'
        # one interval for both ways: the fewest typed departures a day (the coaches a repeating pattern needs), then the fewest slots; a slot
        # holds the real departures within 2 min of it, and up to a fifth of the real coaches may be left off the pattern (listed on the card)
        def slots(deps, I):
            c = collections.Counter((d - 61) % I for d in deps); sl = []
            for m, _ in c.most_common():
                if not any(min((m - x) % I, (x - m) % I) <= 2 for x in sl): sl.append(m)
            sl = sorted(sl, key=lambda m: -sum(1 for d in deps if min(((d - 61) - m) % I, (m - (d - 61)) % I) <= 2))
            best = None
            for k in range(1, min(8, len(sl)) + 1):
                S_ = sorted(sl[:k]); hit = sum(1 for d in deps if any(min(((d - 61) - m) % I, (m - (d - 61)) % I) <= 2 for m in S_))
                if hit >= 0.8 * len(deps): best = S_; break
            return best
        def need_of(P, sa, sz, lay=15):
            ev = sorted([(s_ + 61 + k * P, 'A') for s_ in sa for k in range(3 * 1440 // P)] + [(s_ + 61 + k * P, 'Z') for s_ in sz for k in range(3 * 1440 // P)])
            idle = {'A': [], 'Z': []}; n = 0; arr = []
            for tm, end in ev:
                arr.sort()
                while arr and arr[0][0] <= tm: x = arr.pop(0); idle[x[1]].append(x[0])
                okk = [c for c in idle[end] if c + lay <= tm]
                if okk: idle[end].remove(min(okk))
                else: n += 1
                g = a if end == 'A' else z; arr.append((tm + g['rt'], 'Z' if end == 'A' else 'A'))
            return n
        cand = []                         # the fewest coaches, then the fewest typed departures with no real coach, then the fewest slots
        for I in [480, 360, 288, 240, 180, 160, 144, 120, 96, 90, 80, 72, 60]:
            A_, Z_ = slots(a['deps'], I), slots(z['deps'], I)
            if A_ is None or Z_ is None: continue
            cand.append((need_of(I, A_, Z_), (len(A_) + len(Z_)) * 1440 // I, len(A_) + len(Z_), -I, I, A_, Z_))
        _, _, _, _, P, sa, sz = min(cand)
        off = {k: [hm(d) for d in g['deps'] if not any(min(((d - 61) - m) % P, (m - (d - 61)) % P) <= 2 for m in sl_)] for k, g, sl_ in (('a', a, sa), ('z', z, sz))}
        lay = 15
        ev = sorted([(s_ + 61 + k * P, 'A') for s_ in sa for k in range(3 * 1440 // P)] + [(s_ + 61 + k * P, 'Z') for s_ in sz for k in range(3 * 1440 // P)])
        idle = {'A': [], 'Z': []}; coaches = 0; arr = []
        for tm, end in ev:
            arr.sort()
            while arr and arr[0][0] <= tm: x = arr.pop(0); idle[x[1]].append(x[0])
            okk = [c for c in idle[end] if c + lay <= tm]
            if okk: idle[end].remove(min(okk))
            else: coaches += 1
            g = a if end == 'A' else z; arr.append((tm + g['rt'], 'Z' if end == 'A' else 'A'))
        need = coaches; per = 1440 // P
        WEEK = [dt.date(2026, 12, 14) + dt.timedelta(k) for k in range(7)]
        def week(k): return sorted({d_ for d_, t in CT if t['sp'] % 2 == k and d_ in WEEK})
        for g, k in zip(legs, sorted(dirs)): g['week'] = week(k)
        rows_ = ''
        for g, s in ((a, sa), (z, sz)):
            cell = lambda x: f'<span class="sv">{x}</span><small class="real">{" · ".join(hm((x + 61 + k * P) % 1440) for k in range(per))}</small>'
            part_ = len(g['week']) < 7
            fit = (f'{len(g["deps"])} real coach{"es" if len(g["deps"]) > 1 else ""} {"on the days it runs" if part_ else "a day"} ({", ".join(hm(d) for d in g["deps"])}'
                   + (f'; in the week of 14–20 Dec only on {", ".join(d_.strftime("%a") for d_ in g["week"])}' if part_ else '') + f'); {g["rt"]} min to {E(g["to"])}; '
                   + f'{len(s) * per - (len(g["deps"]) - len(off["a" if g is a else "z"]))} of the {len(s) * per} slots a day have no real coach'
                   + (f'; off the pattern: {", ".join(off["a" if g is a else "z"])}' if off['a' if g is a else 'z'] else ''))
            rows_ += (f'<tr><td>{E(g["fr"])} <span class="arr">→ {E(g["to"])}</span><br><span class="lp">terminus · 1 min early</span></td><td class="n sv">{P}</td><td class="n">{cell(s[0])}</td>'
                      f'<td>{" ".join(cell(x) for x in s[1:]) or "–"}</td><td class="fit">{fit}</td></tr>')
        st = a['stops'] + z['stops'][1:-1] if z['stops'][0] == a['stops'][-1] else a['stops'] + z['stops']
        tm_ = {a['fr'], z['fr']}
        li = ''.join(f'<li>{"<b>" + E(x) + "</b>" if (i == 0 or (i == len(a["stops"]) - 1 and x in tm_)) else E(x)}</li>' for i, x in enumerate(st))
        other = [o for g in legs for o in g['other']]
        fmt = lambda d_: d_.strftime('%a ') + str(d_.day) + d_.strftime(' %b %Y')
        daytxt = fmt(a['day']) if a['day'] == z['day'] else f'{fmt(a["day"])} ({a["fr"]} → {a["to"]}) and {fmt(z["day"])} ({z["fr"]} → {z["to"]})'
        op = line['op'] or 'the operator'
        cid = 'c-' + lic + (f'-{vi + 1}' if len(brno) > 1 else '')
        veh = ''.join(f'<li class="v added"><span class="num veh" data-v="{E(cid[2:])}-{n + 1}"><b>coach {n + 1}</b></span><span class="vt">a coach of {E(op)}; type not in the records</span>'
                      f'<span class="pak">to be picked</span><span class="addn">designed: no record of this coach line on 1–18 Dec</span></li>' for n in range(need))
        body = (f'<p class="lnote"><b>1 Simutrans line:</b> {E(info["name"])}, the part in Czechia: {E(a["fr"])} – {E(a["to"])}, every {P}, {need} coach{"es" if need > 1 else ""}. '
                + (f'{len(a["deps"])} real coach{"es" if len(a["deps"]) > 1 else ""} a day each way' if len(a['deps']) == len(z['deps'])
                   else f'{len(a["deps"])} real coaches a day one way, {len(z["deps"])} the other') + f'; the other slots repeat them every {P} min. Customs points are not stops.</p>'
                + (f'<p class="lnote">Not this variant: {", ".join(sorted({E(" – ".join(nice(s) for s, _, _ in (o[0], o[-1]))) for o in other}))} (other Czech ends).</p>' if other else '')
                + f'<div class="sched"><h4>Simutrans line {E(line["no"])} · every {P} min · {need} coach{"es" if need > 1 else ""}</h4><div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{rows_}</tbody></table></div>'
                + f'<div class="stops"><h5>Stops to build, in order ({len(st)}) · timetable of {daytxt} · bold = timed</h5><ol>{li}</ol><p>Then {E(a["fr"])} again, stop 1.</p></div></div>'
                + f'<p class="brsub">Coaches on {E(line["no"])} · {need} needed</p><ul class="vs">{veh}</ul>')
        OUT[cid] = dict(lic=lic, cid=cid, label=line['no'], title=f'{a["fr"]} – {a["to"]}', sub=f'{op} · licence {lic} · {info["name"]}', need=need, body=body,
                        every=P, typed=[sa, sz], deps=[a['deps'], z['deps']], stops=st)
        info.update(decision='card here', cid=cid, every=P, need=need, deps=[[hm(x) for x in a['deps']], [hm(x) for x in z['deps']]], legs=f'{a["fr"]} → {a["to"]} / {z["fr"]} → {z["to"]}')
        DEC.append(info)
json.dump(OUT, open(os.path.join(HERE, 'data', 'brno-bus_coaches.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(DEC, open(os.path.join(HERE, 'data', 'brno-bus_coaches_decisions.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for d in DEC: print(d['lic'], d['no'], d['decision'], d.get('why', ''), d.get('legs', ''), d.get('deps', ''), 'every', d.get('every', ''), 'need', d.get('need', ''), d.get('ends_differ', ''))

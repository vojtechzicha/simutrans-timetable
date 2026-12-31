"""The coaches the plan puts on "Praha: buses" (structure.json sheets.praha-bus: 31 international coaches with a Prague licence) ->
data/praha-bus_coaches_decisions.json (each one: a card here, another sheet, or left out, with the reason) and data/praha-bus_coaches.json
(the cards of this page).   python3 -I kraj/praha-bus_coaches.py

Reader: karvinsko_coaches.py's, copied (CIS JŘ bus export of 11 Dec 2026, the version valid on the day; stops in timetable order; times
run on past midnight), plus each stop's state and okres code where the timetable gives them (JDF 1.11), so a stop abroad is never taken
for a Czech one (the plan's list took Vodice HR, Jesenice SLO, Krakovec UA). Customs points (CLO, ZOLL) are not stops.
Rule (owner, 11 Dec 2026): a coach goes on the sheet of its end away from Praha; one that crosses the border is in when it has more than one
stop in Czechia. Its Czech end away from Praha decides the sheet (as Karvinsko took PRAHA-MINSK via Ostrava, and Ostrava: buses 000273):
only a coach whose Czech stops are all in Praha has its card here. Day: Tue 15 Dec 2026, else the nearest day it runs (to Mon 21 Dec).
JAN: coaches with a new timetable from January 2027 are read on the export of 30 Dec 2026 instead, from Tue 12 Jan (000213: a new version from 11 Jan).
Interval: the one the real departures have (each exact on a slot, at most 8 slots, fewest slots with no coach, at most 480).
Days: a JDF trip's day codes count from the day it leaves its first stop, so a coach from abroad that reaches Praha after midnight runs in
Czechia a day (or more) later. Each trip is placed on the day of its first Czech call (cz_day: midnights counted along the trip as backward
steps of more than 3 h, so a border time-zone step is not one); the direction's day and the days of the week of 14-20 Dec are Czech days."""
import collections, csv, datetime as dt, io, json, math, os, re, sys, zipfile, html
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
E = lambda s: html.escape(str(s), quote=True)
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
Z = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-11', 'JDF_bus.zip'))
ST = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']['praha-bus']
COACH = [l for l in ST['lines'] if l['cls'] == 'long']
WANT = {k for l in COACH for k in l['lic']}
def rows(b_): return list(csv.reader(io.StringIO(b_.decode('cp1250', 'replace').replace(';\r\n', '\n').replace(';\n', '\n'))))
def d8(s):
    try: return dt.date(int(s[4:8]), int(s[2:4]), int(s[:2]))
    except Exception: return None
JAN = {'000213'}
ZJ = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-30', 'JDF_bus.zip'))
zof = lambda lic: ZJ if lic in JAN else Z
VER = collections.defaultdict(list); RESTR = {}     # (licence, trip, stop) -> {'(' alighting only, ')' boarding only} (JDF fixed codes 21 / 22)
for z_, n in [(Z, n) for n in Z.namelist()] + [(ZJ, n) for n in ZJ.namelist()]:
    try: i = zipfile.ZipFile(io.BytesIO(z_.read(n)))
    except zipfile.BadZipFile: continue
    F = {x.lower(): x for x in i.namelist()}
    if 'linky.txt' not in F: continue
    for L in rows(i.read(F['linky.txt'])):
        if L and L[0] in WANT and z_ is zof(L[0]):
            ds = [x for x in (d8(c) for c in L[3:] if len(c) == 8 and c.isdigit()) if x and 2000 < x.year < 2100]
            if len(ds) >= 2: VER[L[0]].append((ds[0], ds[1], n, L[1]))
def version(lic, day):
    ok = [v for v in VER.get(lic, []) if v[0] <= day <= v[1]]
    ok.sort(key=lambda v: (-v[0].toordinal(), v[1].toordinal())); return ok[0] if ok else None
def mins(s): return int(s[:2]) * 60 + int(s[2:]) if len(s) == 4 and s.isdigit() else None
def trips(lic, day):
    v = version(lic, day)
    if not v: return None, []
    i = zipfile.ZipFile(io.BytesIO(zof(lic).read(v[2]))); F = {x.lower(): x for x in i.namelist()}; g = lambda k: rows(i.read(F[k])) if k in F else []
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
J0 = lambda lic: dt.timedelta(28 if lic in JAN else 0)                           # Tue 15 Dec -> Tue 12 Jan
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
        _TR[lic] = [(d + dt.timedelta(cz_off(t, line)), t) for d in [x + J0(lic) for x in STARTS] for t in trips(lic, d)[1] if len(cz_of(t, line)) >= 2]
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
for line in ST['lines']:
    lic = line['lic'][0]; dirs = {}; info = dict(lic=lic, no=line['no'], name=line['name'], op=line['op'])
    CT = czech_trips(lic, line)
    for day in [x + J0(lic) for x in DAYS]:
        for cday, t in CT:
            if cday != day: continue
            k = t['sp'] % 2; cz = cz_of(t, line)
            if k in dirs and dirs[k][0] != day: continue
            dirs.setdefault(k, (day, []))[1].append((t, mono(cz)))
        if len(dirs) == 2: break
    if not dirs:
        info.update(decision='left out', why='no trip with two Czech stops on Tue 15 – Mon 21 Dec 2026'); DEC.append(info); continue
    stops_cz = {}; far = set()
    for k, (day, L) in dirs.items():
        for t, cz in L:
            nonp = [s for s, _, _ in cz if not PRAHA(s, t)]
            for s, _, _ in cz: stops_cz.setdefault(s, t['cc'].get(s, ('', ''))[1])
            if nonp:
                end = cz[0][0] if not PRAHA(cz[0][0], t) else cz[-1][0]
                far.add((end, t['cc'].get(end, ('', ''))[1], len(cz)))
    info['days'] = {('odd' if k else 'even'): str(day) for k, (day, _) in dirs.items()}
    info['cz'] = sorted(stops_cz)
    if far:
        top = max(far, key=lambda x: x[2])                      # the trip with the most Czech stops reaches furthest
        sh = [sheet_of(top[1])] + sorted({sheet_of(o) for _, o, _ in far if o} - {sheet_of(top[1])})
        info.update(decision='other sheet', sheet=sh, far=sorted({f'{nice(s)} ({o})' for s, o, _ in far}),
                    why='its Czech end away from Praha is ' + nice(top[0]) + (' (other trips end in Czechia at ' + ', '.join(sorted({nice(s) for s, _, _ in far} - {nice(top[0])})) + ')' if len({s for s, _, _ in far}) > 1 else ''))
        DEC.append(info); continue
    # all Czech stops in Praha: the card is here
    legs = []
    for k, (day, L) in sorted(dirs.items()):
        ends = collections.Counter((c[0][0], c[-1][0]) for _, c in L).most_common(1)[0][0]
        mine = [c for _, c in L if (c[0][0], c[-1][0]) == ends]
        legs.append(dict(day=day, fr=nice(ends[0]), to=nice(ends[1]), stops=[nice(s) for s, _, _ in max(mine, key=len)],
                         deps=sorted({c[0][2] % 1440 for c in mine}), rt=round(sum(c[-1][1] - c[0][2] for c in mine) / len(mine)),
                         other=[c for _, c in L if (c[0][0], c[-1][0]) != ends]))
    def ride(k):                      # can anyone travel between two Czech stops of this direction? ('(' alighting only, ')' boarding only)
        day, L = dirs[k]; out_ = False
        for t, c in L:
            r_ = [RESTR.get((lic, str(t['sp']), s_), set()) for s_, _, _ in c]
            out_ |= any('(' not in r_[i] and ')' not in r_[j] for i in range(len(r_)) for j in range(i + 1, len(r_)))
        return out_
    info['domestic'] = {('odd' if k else 'even'): ride(k) for k in dirs}
    if len(legs) == 1:
        info.update(decision='left out', why=f'one direction only in Czechia on 15–21 Dec ({legs[0]["fr"]} → {legs[0]["to"]})'); DEC.append(info); continue
    a, z = legs
    if a['fr'] != z['to'] or a['to'] != z['fr']: info['ends_differ'] = f'{a["fr"]} → {a["to"]}, {z["fr"]} → {z["to"]}'
    n = max(len(a['deps']), len(z['deps']))
    I, sa = pick(a['deps']); I2, sz = pick(z['deps'])
    P = max(I, I2); sa = sorted({(d - 61) % P for d in a['deps']}); sz = sorted({(d - 61) % P for d in z['deps']})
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
    need = coaches
    rows_ = ''
    per = 1440 // P
    WEEK = [dt.date(2026, 12, 14) + J0(lic) + dt.timedelta(k) for k in range(7)]          # the days of the week of Tue 15 Dec each direction runs in Czechia
    def week(k):
        return sorted({d_ for d_, t in CT if t['sp'] % 2 == k and d_ in WEEK})
    for g, k in zip(legs, sorted(dirs)): g['week'] = week(k)
    for g, s in ((a, sa), (z, sz)):
        cell = lambda x: f'<span class="sv">{x}</span><small class="real">{" · ".join(hm((x + 61 + k * P) % 1440) for k in range(per))}</small>'
        part = len(g['week']) < 7
        fit = (f'{len(g["deps"])} real coach{"es" if len(g["deps"]) > 1 else ""} {"on the days it runs" if part else "a day"} ({", ".join(hm(d) for d in g["deps"])}'
               + (f'; in the week of {"11–17 Jan" if lic in JAN else "14–20 Dec"} only on {", ".join(d_.strftime("%a") for d_ in g["week"])}' if part else '') + f'); {g["rt"]} min to {E(g["to"])}; '
               + f'{len(s) * per - len(g["deps"])} of the {len(s) * per} slots a day have no real coach')
        rows_ += (f'<tr><td>{E(g["fr"])} <span class="arr">→ {E(g["to"])}</span><br><span class="lp">terminus · 1 min early</span></td><td class="n sv">{P}</td><td class="n">{cell(s[0])}</td>'
                  f'<td>{" ".join(cell(x) for x in s[1:]) or "–"}</td><td class="fit">{fit}</td></tr>')
    st = a['stops'] + z['stops'][1:-1] if z['stops'][0] == a['stops'][-1] else a['stops'] + z['stops']
    li = ''.join(f'<li>{"<b>" + E(x) + "</b>" if (i == 0 or i == len(a["stops"]) - 1) else E(x)}</li>' for i, x in enumerate(st))
    other = [o for g in legs for o in g['other']]
    fmt = lambda d_: d_.strftime('%a ') + str(d_.day) + d_.strftime(' %b %Y')
    daytxt = fmt(a['day']) if a['day'] == z['day'] else f'{fmt(a["day"])} ({a["fr"]} → {a["to"]}) and {fmt(z["day"])} ({z["fr"]} → {z["to"]})'
    cid = 'c-' + lic
    body = (f'<p class="lnote"><b>1 Simutrans line:</b> {E(line["name"])}, the part in Czechia: {E(a["fr"])} – {E(a["to"])}, every {P}, {need} coach{"es" if need > 1 else ""}. '
            f'Its Czech stops are all in Praha; the rest of the route is abroad and not modelled. '
            + (f'{len(a["deps"])} real coach{"es" if len(a["deps"]) > 1 else ""} a day each way' + (' on the days it runs' if len(a['week']) < 7 or len(z['week']) < 7 else '')
               if len(a['deps']) == len(z['deps'])
               else f'{len(a["deps"])} real coaches a day one way, {len(z["deps"])} the other') + f'; the other slots repeat it every {P} min.'
            + ('' if any(info['domestic'].values()) else ' In real life nobody travels between its Prague stops: towards abroad they are for boarding only, from abroad for alighting only.') + '</p>'
            + (f'<p class="lnote">Not this variant: {", ".join(E(" – ".join(nice(s) for s, _, _ in (o[0], o[-1]))) for o in other)} (other Czech ends).</p>' if other else '')
            + f'<div class="sched"><h4>Simutrans line {E(lic)} · every {P} min · {need} coach{"es" if need > 1 else ""}</h4><div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{rows_}</tbody></table></div>'
            + f'<div class="stops"><h5>Stops to build, in order ({len(st)}) · timetable of {daytxt} · bold = timed</h5><ol>{li}</ol><p>Then {E(a["fr"])} again, stop 1.</p></div></div>'
            + f'<p class="brsub">Coaches on {E(lic)} · {need} needed</p><ul class="vs">' + ('<li class="v added"><div class="num">to come</div><div class="vt">no record of this coach yet: chosen with the kraj roster (' + E(line['op']) + ')</div></li>') * need + '</ul>')
    OUT[lic] = dict(cid=cid, label=lic, title=f'{a["fr"]} – {a["to"]}', sub=f'{line["op"]} · licence {lic} · {line["name"]}', need=need, body=body,
                    ends=[a['fr'], a['to']], deps=[a['deps'], z['deps']], days=[str(a['day']), str(z['day'])], typed=[sa, sz], every=P, stops=st)
    info.update(decision='card here', cid=cid, every=P, need=need, deps=[[hm(x) for x in a['deps']], [hm(x) for x in z['deps']]], legs=f'{a["fr"]} → {a["to"]} / {z["fr"]} → {z["to"]}', domestic=info['domestic'])
    DEC.append(info)
json.dump(OUT, open(os.path.join(HERE, 'data', 'praha-bus_coaches.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(DEC, open(os.path.join(HERE, 'data', 'praha-bus_coaches_decisions.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for d in DEC: print(d['lic'], d['no'], d['decision'], d.get('sheet', ''), d.get('why', ''), d.get('days', ''), d.get('deps', ''), d.get('every', ''), d.get('need', ''), d.get('ends_differ', ''))

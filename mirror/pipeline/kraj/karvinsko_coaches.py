"""The coaches the plan puts on Karvinsko · Orlovsko · Havířovsko (structure.json, class "long": the long-distance and international coaches
whose end away from Praha is Ostrava or Karviná) -> data/karvinsko_coaches.json {licence: {label, title, sub, need, body}} for
adapters/karvinsko.py.   python3 -I kraj/karvinsko_coaches.py

Read from the CIS JŘ bus export of 11 Dec 2026 (the version valid on the day a trip runs; rule as everywhere: latest valid-from, then the
shortest validity). Unlike the shared reader (tram lib jdf_trips), a trip's stops are taken in the order of the timetable (stop number,
rising for odd trip numbers, falling for even ones) and times run on past midnight, so a coach that runs overnight keeps its order.
Day: Tue 15 Dec 2026. A direction with no trip on Tuesday takes its trip of the nearest day it runs (Wed 16 – Mon 21 Dec), said on the card.

The game line runs between the coach's first and last stop in Czechia (customs points, CLO / ZOLL, are not stops; the owner, 11 Dec 2026:
a coach is in when it has more than one Czech stop). Both ends are timed at the real departure, every 480 (the longest interval; a coach
runs once or twice a day, so two of the three slots a day have no real coach: the bend the owner allowed for sparse lines, 20 Oct 2026);
the coach waits only at its ends. Two trips a day the same way (316: Wien - Brno twice, Ostrava once) are typed as Also at only where both
reach the same Czech end. Vehicles: hko_buses.COACHES; only 870107 has a card
on the page (adapters/karvinsko.py), the others are the list "Coaches: to come" of karvinsko_spec.py, from the fields of this file.
22 Dec 2026: the card names the days each direction runs (28 days from 14 Dec 2026), 870107 runs every 180 (FORM: the real coaches leave Brno at
10:10, 12:40 and 15:42, gaps of 150 and 182 minutes, so three hours is the plain interval near them, and two coaches do it), and 910145 is left out: its timetable ended on 12 Dec 2026."""
import collections, csv, datetime as dt, io, json, math, os, re, sys, zipfile, html
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
E = lambda s: html.escape(str(s), quote=True)
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
Z = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-11', 'JDF_bus.zip'))
ST = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']['karvinsko']
COACH = [l for l in ST['lines'] if l['cls'] == 'long']
WANT = {k for l in COACH for k in l['lic']}
def rows(b_): return list(csv.reader(io.StringIO(b_.decode('cp1250', 'replace').replace(';\r\n', '\n').replace(';\n', '\n'))))
def d8(s):
    try: return dt.date(int(s[4:8]), int(s[2:4]), int(s[:2]))
    except Exception: return None
VER = collections.defaultdict(list)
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
    zst = {r[0]: (','.join(x for x in r[1:4] if x), r[5] if len(r) > 5 else '') for r in g('zastavky.txt')}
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
        call[r[1]].append((int(r[2]), zst[r[3]][0], a_ if a_ is not None else d_, d_ if d_ is not None else a_))
    out = []
    for sp, vv in call.items():
        vv.sort(key=lambda x: x[0] if int(sp) % 2 else -x[0])
        out.append(dict(sp=int(sp), raw=[(s, a, dpt) for _, s, a, dpt in vv]))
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
                  ('žel.st.', 'železniční stanice'), ('aut.nád', 'autobusové nádraží'), ('tř.hotel', 'třída, hotel'), ('tř.', 'třída '), ('nám.', 'náměstí'), ('Fakultní nem.', 'Fakultní nemocnice')):
        s = s.replace(a, b_)
    return re.sub(r'\s+', ' ', s).strip()
OUT = {}; REPORT = []
SCAN = [dt.date(2026, 12, 14) + dt.timedelta(k) for k in range(28)]; WD = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
FORM = {'870107': dict(every=180, deps={0: [760], 1: [910]}, note='The real coaches leave Brno at 10:10 (to Olomouc), 12:40 and 15:42 and Ostrava at 7:15, 8:20 and 15:10 (to Prostějov) on workdays; here every three hours, at the minutes of the 12:40 and the 15:10.')}
def days_of(lic, k, line):
    """the weekdays a direction (parity of the trip numbers) runs on, as text"""
    n = collections.Counter(d.weekday() for d in SCAN if any(t['sp'] % 2 == k and len([x for x in t['raw'] if czech(x[0], line)]) >= 2 for t in trips(lic, d)[1]))
    if lic in FORM: return 'workdays (and Sundays at other times)'
    on = [w for w in range(7) if n[w] >= 2]                # 2 of 4 weeks: the Christmas holidays may take a day or two
    return 'every day' if len(on) == 7 else 'workdays' if on == [0, 1, 2, 3, 4] else ' and '.join([', '.join(WD[w] for w in on[:-1]), WD[on[-1]]]) if len(on) > 1 else WD[on[0]] if on else 'some days'
DAYS = [dt.date(2026, 12, 15)] + [dt.date(2026, 12, 15) + dt.timedelta(k) for k in (1, 2, 3, 4, 5, 6)]
for line in COACH:
    lic = line['lic'][0]
    dirs = {}                      # direction (odd / even trip numbers) -> (day, trip with only its Czech stops)
    used_day = {}
    for day in DAYS:
        v, tr = trips(lic, day)
        for t in tr:
            k = t['sp'] % 2; cz = mono([x for x in t['raw'] if czech(x[0], line)])
            if len(cz) < 2 or k in dirs and dirs[k][0] == DAYS[0]: continue
            if k not in dirs: dirs[k] = (day, cz, [t])
            elif dirs[k][0] == day: dirs[k][2].append(t)
        if len(dirs) == 2 and all(dirs[k][0] for k in dirs): break
    if not dirs:
        REPORT.append((lic, line['name'], 'its timetable ended on 12 Dec 2026 and the export has no new one' if not version(lic, DAYS[0]) else 'no trip with two Czech stops')); continue
    # all trips of the day of each direction, Czech part
    legs = []
    for k, (day, cz, _) in sorted(dirs.items()):
        v, tr = trips(lic, day)
        same = [mono([x for x in t['raw'] if czech(x[0], line)]) for t in tr if t['sp'] % 2 == k]
        same = [c for c in same if len(c) >= 2]
        ends = collections.Counter((c[0][0], c[-1][0]) for c in same).most_common(1)[0][0]
        mine = [c for c in same if (c[0][0], c[-1][0]) == ends]
        legs.append(dict(day=day, fr=nice(ends[0]), to=nice(ends[1]), stops=[nice(s) for s, _, _ in max(mine, key=len)],
                         deps=sorted({c[0][2] % 1440 for c in mine}), rt=round(sum(c[-1][1] - c[0][2] for c in mine) / len(mine)),
                         other=[c for c in same if (c[0][0], c[-1][0]) != ends]))
    if len(legs) == 1:
        REPORT.append((lic, line['name'], 'one direction only on 15-21 Dec (%s -> %s)' % (legs[0]['fr'], legs[0]['to']))); continue
    a, z = legs
    if a['fr'] != z['to'] or a['to'] != z['fr']:
        REPORT.append((lic, line['name'], 'the two directions have different Czech ends: %s -> %s, %s -> %s' % (a['fr'], a['to'], z['fr'], z['to'])))
    P = FORM.get(lic, {}).get('every', 480); lay = 12 if lic in FORM else 15
    kk = sorted(dirs)
    if lic in FORM:
        for g, k in ((a, kk[0]), (z, kk[1])): g['real'] = g['deps']; g['deps'] = FORM[lic]['deps'][k]
    a['on'], z['on'] = days_of(lic, kk[0], line), days_of(lic, kk[1], line)
    def typed(deps): return sorted({(d - 61) % P for d in deps})
    # need: follow one coach round its slots (every 480): from a's slot to z's first slot after arrival + lay, back to a's
    def nxt(t, slots):
        return min(((s + 61 - t) % P for s in slots)) + t
    s_a, s_z = typed(a['deps']), typed(z['deps'])
    # need: coaches in a steady day, each departure takes a coach that has stood at least `lay` min at that end (else a new coach)
    ev = sorted([(s_ + 61 + k * P, 'A') for s_ in s_a for k in range(15)] + [(s_ + 61 + k * P, 'Z') for s_ in s_z for k in range(15)])
    idle = {'A': [], 'Z': []}; coaches = 0; arr = []
    for tm, end in ev:
        arr.sort()
        while arr and arr[0][0] <= tm: x = arr.pop(0); idle[x[1]].append(x[0])
        ok = [c for c in idle[end] if c + lay <= tm]
        if ok: idle[end].remove(min(ok))
        else: coaches += 1
        g = a if end == 'A' else z; arr.append((tm + g['rt'], 'Z' if end == 'A' else 'A'))
    need = coaches
    rows_ = ''
    for g, s in ((a, s_a), (z, s_z)):
        cell = lambda x: f'<span class="sv">{x}</span><small class="real">{" · ".join(hm(t) for t in sorted((x + 61 + k * P) % 1440 for k in range(1440 // P)))}</small>'
        fit = f'real: {", ".join(hm(d) for d in g.get("real", g["deps"]))}, {g["on"]}; {g["rt"]} min to {E(g["to"])}'
        rows_ += (f'<tr><td>{E(g["fr"])} <span class="arr">→ {E(g["to"])}</span></td><td class="n sv">{P}</td><td class="n">{cell(s[0])}</td>'
                  f'<td>{" ".join(cell(x) for x in s[1:]) or "–"}</td><td class="fit">{fit}</td></tr>')
    st = a['stops'] + z['stops'][1:-1] if z['stops'][0] == a['stops'][-1] else a['stops'] + z['stops']
    li = ''.join(f'<li>{"<b>" + E(x) + "</b>" if x in (a["fr"], z["fr"]) and (i in (0, len(a["stops"]) - 1)) else E(x)}</li>' for i, x in enumerate(st))
    other = [] if lic in FORM else [o for g in legs for o in g['other']]
    run = f'Runs {a["on"]}.' if a['on'] == z['on'] else f'From {a["fr"]} {a["on"]}, from {z["fr"]} {z["on"]}.'
    # the game repeats the timetable: how many of the departures a day are the real coach's
    rest = FORM[lic]['note'] if lic in FORM else ('The game runs it every eight hours; one departure in three is the real coach.' if len(a['deps']) == 1 else 'The game runs it every eight hours; two departures in six are the real coaches.')
    body = (f'<p class="lnote"><b>1 Simutrans line:</b> every {P}, {need} coach{"es" if need > 1 else ""}. {E(line["name"])}: the part in Czechia. {E(run)} {E(rest)}</p>'
            + (f'<p class="lnote">Not this variant: {", ".join(E(" – ".join(nice(s) for s, _, _ in (o[0], o[-1]))) for o in other)} (other Czech ends).</p>' if other else '')
            + f'<div class="sched"><h4>Simutrans line {E(line["no"])} · every {P} min · {need} coach{"es" if need > 1 else ""}</h4><div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{rows_}</tbody></table></div>'
            + f'<div class="stops"><h5>Stops to build, in order ({len(st)}) · bold = timed</h5><ol>{li}</ol><p>Then {E(a["fr"])} again, stop 1.</p></div></div>')
    OUT[lic] = dict(label=line['no'], title=f'{a["fr"]} – {a["to"]}', sub=f'{line["op"]} · licence {lic} · {line["name"]}', need=need, body=body,
                    ends=[a['fr'], a['to']], deps=[a['deps'], z['deps']], days=[a['on'], z['on']], every=P, typed=[s_a, s_z], stops=[a['stops'], z['stops']],
                    op=line['op'], route=line['name'], real=[a.get('real', a['deps']), z.get('real', z['deps'])], rt=[a['rt'], z['rt']])
    print(lic, line['no'], a['fr'], '->', a['to'], [hm(x) for x in a['deps']], a['day'], '|', z['fr'], '->', z['to'], [hm(x) for x in z['deps']], z['day'], '| need', need, '| stops', len(st))
json.dump(OUT, open(os.path.join(HERE, 'data', 'karvinsko_coaches.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(REPORT, open(os.path.join(HERE, 'data', 'karvinsko_coaches_left.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
for r in REPORT: print('LEFT', *r)

"""The coaches the plan puts on Kladensko (structure.json, class "long": 000183 Tjačiv – Kladno; copied from karvinsko_coaches.py, 17 Dec 2026;
its end away from Praha is Kladno) -> data/kladensko_coaches.json {licence: {label, title, sub, need, body}} for
adapters/kladensko.py.   python3 -I kraj/kladensko_coaches.py

Read from the CIS JŘ bus export of 11 Dec 2026 (the version valid on the day a trip runs; rule as everywhere: latest valid-from, then the
shortest validity). Unlike the shared reader (tram lib jdf_trips), a trip's stops are taken in the order of the timetable (stop number,
rising for odd trip numbers, falling for even ones) and times run on past midnight, so a coach that runs overnight keeps its order.
Day: Tue 15 Dec 2026. A trip's days (fixed codes, time codes) are those of its start: a coach that leaves Tjačiv on Monday afternoon is in Czechia
on Tuesday morning, so each day takes the trips whose part in Czechia falls on it, started that day or up to two days before (17 Dec 2026; before,
the days were applied to the Czech stops, and the card said Brno 6:10 ran on Wednesday, not Tuesday). The whole trip is walked in its running
order: a step back of up to three hours is a time-zone border (Ukraine is an hour ahead), a larger one is midnight. A direction with no trip on
Tuesday takes its trip of the nearest day it runs (Wed 16 – Mon 21 Dec), said on the card. The card names the weekdays each direction runs.

The game line runs between the coach's first and last stop in Czechia (customs points, CLO / ZOLL, are not stops; the owner, 11 Dec 2026:
a coach is in when it has more than one Czech stop). Both ends are timed at the real departure, every 480 (the longest interval; a coach
runs once or twice a day, so two of the three slots a day have no real coach: the bend the owner allowed for sparse lines, 20 Oct 2026);
the coach waits only at its ends. Two trips a day the same way (316: Wien - Brno twice, Ostrava once) are typed as Also at only where both
reach the same Czech end. Buses: none recorded; the coordinator picks them."""
import collections, csv, datetime as dt, io, json, math, os, re, sys, zipfile, html
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
E = lambda s: html.escape(str(s), quote=True)
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
Z = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-11', 'JDF_bus.zip'))
ST = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']['kladensko']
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
def walk(raw):
    """absolute times of a whole trip in its running order: midnight adds a day, a step back of up to 3 h is a time-zone border"""
    back = lambda r: sum(1 for x, y in zip(r, r[1:]) if y[1] < x[2])      # steps back: few in the running order (midnight, borders)
    if back(raw[::-1]) < back(raw): raw = raw[::-1]
    seq = []; off = 0; last = None
    for s_, a, dpt in raw:
        if last is not None and a + off < last - 180: off += 1440
        ta = a + off; td = dpt + off
        if td < ta - 180: td += 1440; off += 1440
        seq.append((s_, ta, td)); last = td
    return seq
def czech_on(lic, D, line):
    """(trip, its part in Czechia with times of day D) of every trip whose Czech part runs on D, started on D or up to two days before"""
    out = []
    for back_ in (0, 1, 2):
        O = D - dt.timedelta(back_); v, tr = trips(lic, O)
        for t in tr:
            cz = [x for x in walk(t['raw']) if czech(x[0], line)]
            if len(cz) < 2 or cz[0][2] // 1440 != back_: continue
            out.append((dict(t, back=back_), [(s_, a - back_ * 1440, d - back_ * 1440) for s_, a, d in cz]))
    return out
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
OUT = {}; REPORT = []
DAYS = [dt.date(2026, 12, 15)] + [dt.date(2026, 12, 15) + dt.timedelta(k) for k in (1, 2, 3, 4, 5, 6)]
for line in COACH:
    lic = line['lic'][0]
    dirs = {}                      # direction (odd / even trip numbers) -> (day, trip with only its Czech stops)
    used_day = {}
    for day in DAYS:
        for t, cz in czech_on(lic, day, line):
            k = t['sp'] % 2
            if len(cz) < 2 or k in dirs and dirs[k][0] == DAYS[0]: continue
            if k not in dirs: dirs[k] = (day, cz, [t])
            elif dirs[k][0] == day: dirs[k][2].append(t)
        if len(dirs) == 2 and all(dirs[k][0] for k in dirs): break
    if not dirs:
        REPORT.append((lic, line['name'], 'no trip with two Czech stops on 15-21 Dec 2026')); continue
    # all trips of the day of each direction, Czech part
    legs = []
    for k, (day, cz, _) in sorted(dirs.items()):
        same = [cz for t, cz in czech_on(lic, day, line) if t['sp'] % 2 == k]
        same = [c for c in same if len(c) >= 2]
        ends = collections.Counter((c[0][0], c[-1][0]) for c in same).most_common(1)[0][0]
        mine = [c for c in same if (c[0][0], c[-1][0]) == ends]
        WEEK = [dt.date(2026, 12, 14) + dt.timedelta(i) for i in range(7)]
        wd = [d.strftime('%a') for d in WEEK if any(t['sp'] % 2 == k for t, _ in czech_on(lic, d, line))]
        prev = any(t['back'] for t, _ in czech_on(lic, day, line) if t['sp'] % 2 == k)
        legs.append(dict(day=day, wd=wd, prev=prev, fr=nice(ends[0]), to=nice(ends[1]), stops=[nice(s) for s, _, _ in max(mine, key=len)],
                         deps=sorted({c[0][2] % 1440 for c in mine}), rt=round(sum(c[-1][1] - c[0][2] for c in mine) / len(mine)),
                         other=[c for c in same if (c[0][0], c[-1][0]) != ends]))
    if len(legs) == 1:
        REPORT.append((lic, line['name'], 'one direction only on 15-21 Dec (%s -> %s)' % (legs[0]['fr'], legs[0]['to']))); continue
    a, z = legs
    if a['fr'] != z['to'] or a['to'] != z['fr']:
        REPORT.append((lic, line['name'], 'the two directions have different Czech ends: %s -> %s, %s -> %s' % (a['fr'], a['to'], z['fr'], z['to'])))
    P = 480; lay = 15
    def wds(w):
        n = {'Mon': 'Monday', 'Tue': 'Tuesday', 'Wed': 'Wednesday', 'Thu': 'Thursday', 'Fri': 'Friday', 'Sat': 'Saturday', 'Sun': 'Sunday'}
        w = [n[x] for x in w]; return ', '.join(w[:-1]) + ' and ' + w[-1] if len(w) > 1 else w[0]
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
        cell = lambda x: f'<span class="sv">{x}</span><small class="real">{" · ".join(hm((x + 61 + k * P) % 1440) for k in range(3))}</small>'
        fit = (f'{len(g["deps"])} real coach{"es" if len(g["deps"]) > 1 else ""} ({", ".join(hm(d) for d in g["deps"])}'
               + (' on Tuesday' if g['day'] == DAYS[0] else f', on {g["day"].strftime("%a %-d %b")}: none on Tuesday') + f', runs {wds(g["wd"])}); {g["rt"]} min to {E(g["to"])}')
        rows_ += (f'<tr><td>{E(g["fr"])} <span class="arr">→ {E(g["to"])}</span></td><td class="n sv">{P}</td><td class="n">{cell(s[0])}</td>'
                  f'<td>{" ".join(cell(x) for x in s[1:]) or "–"}</td><td class="fit">{fit}</td></tr>')
    st = a['stops'] + z['stops'][1:-1] if z['stops'][0] == a['stops'][-1] else a['stops'] + z['stops']
    li = ''.join(f'<li>{"<b>" + E(x) + "</b>" if x in (a["fr"], z["fr"]) and (i in (0, len(a["stops"]) - 1)) else E(x)}</li>' for i, x in enumerate(st))
    other = [o for g in legs for o in g['other']]
    body = (f'<p class="lnote"><b>1 Simutrans line:</b> {E(line["name"])}, the part in Czechia: {E(a["fr"])} – {E(a["to"])}, every 480, {need} coach{"es" if need > 1 else ""}. '
            + (f'On Tuesday 15 Dec the real coach runs once each way: {E(a["fr"])} {", ".join(hm(d) for d in a["deps"])} and {E(z["fr"])} {", ".join(hm(d) for d in z["deps"])}'
               + ''.join(f' ({E(g["fr"])} {", ".join(hm(d) for d in g["deps"])} is the coach that left {E(re.sub(r" [(].*", "", line["name"].split("-")[0]).strip())} the afternoon before)' for g in (a, z) if g['prev']) + '. '
               if a['day'] == z['day'] == DAYS[0] else '')
            + 'Not every day: see the rows. The other two slots a day have no real coach. Customs points are not stops.</p>'
            + (f'<p class="lnote">Not this variant: {", ".join(E(" – ".join(nice(s) for s, _, _ in (o[0], o[-1]))) for o in other)} (other Czech ends).</p>' if other else '')
            + f'<div class="sched"><h4>Simutrans line {E(line["no"])} · every 480 min · {need} coach{"es" if need > 1 else ""}</h4><div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{rows_}</tbody></table></div>'
            + f'<div class="stops"><h5>Stops to build, in order ({len(st)}) · bold = timed</h5><ol>{li}</ol><p>Then {E(a["fr"])} again, stop 1.</p></div></div>'
            + f'<p class="brsub">Coaches on {E(line["no"])} · {need} needed</p><ul class="vs">' + ('<li class="v added"><div class="num">to come</div><div class="vt">no record of this coach yet; the coordinator picks it (' + E(line['op']) + ')</div></li>') * need + '</ul>')
    OUT[lic] = dict(label=line['no'], title=f'{a["fr"]} – {a["to"]}', sub=f'{line["op"]} · licence {lic} · {line["name"]}', need=need, body=body,
                    ends=[a['fr'], a['to']], deps=[a['deps'], z['deps']], days=[str(a['day']), str(z['day'])], typed=[s_a, s_z])
    print(lic, line['no'], a['fr'], '->', a['to'], [hm(x) for x in a['deps']], a['day'], '|', z['fr'], '->', z['to'], [hm(x) for x in z['deps']], z['day'], '| need', need, '| stops', len(st))
json.dump(OUT, open(os.path.join(HERE, 'data', 'kladensko_coaches.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(REPORT, open(os.path.join(HERE, 'data', 'kladensko_coaches_left.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
for r in REPORT: print('LEFT', *r)

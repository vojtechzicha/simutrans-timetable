"""The finished Olomouc page against the timetable, read again from the feeds with a reader of its own:  python3 kraj/olomouc_check.py [-v]
- every typed value: the real minute it stands for, and the real departures of the line at that stop towards the row's next stop
- every stop list: in order on a real trip of the line (or two real halves), and the legs join up
- buses: every typed slot of every row over the common period of the rows; each arrival takes the next slot (real running times; a turn of 2 min, or the shorter real one of the same vehicle:
  course number in the trip id), no slot twice. The time all vehicles spend in one period, divided by the period, is their number. Turns under 2 min, also after the longest real trip, must be named under To check
- service: typed departures against the real ones at the row's first own stretch, in the line's busiest two hours of 13:00-18:00 and in 15:00-17:00
- coverage 13:00-19:00, vehicles (count = need, none twice), pak objects in the checkout, links and double ids"""
import collections, csv, datetime, glob, html, io, json, math, os, re, statistics, sys, unicodedata, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); ROOT = os.path.dirname(PIPE); V = '-v' in sys.argv; bad = 0; DAY = datetime.date(2027, 1, 12)
LEFT = {'10', '24', '29'}; # stretches with fewer typed departures than real ones, and why that is right
KNOWN = {('11', 'Droždínská zatáčka > Samotišky'): 'the ZOO line goes by Droždín, dol. konec there', ('14', ''): 'short trips Panelárna – Hlavní nádraží until 14:35, before the peak; from 15:00 none is missing'}
PAGE = open(os.path.join(HERE, 'data', 'olomouc_cards.html'), encoding='utf-8').read(); hm = lambda m: f'{m // 60}:{m % 60:02d}'
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
tx = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()
def full(x):
    for a, c in ((r'^Nám\.\s*', 'Náměstí '), (r'\bnám\.', 'náměstí'), (r'Aut\.\s*nádr(aží|\.)', 'Autobusové nádraží'), (r'kremat\.', 'krematorium'), (r',(?=\S)', ', '), (r'nádr\.', 'nádraží'), (r'bazil\.', 'bazilika')): x = re.sub(a, c, x)
    return x
# ---- trips of the day: {line: [(course, [(stop, arrival, departure)])]}
T = collections.defaultdict(list); z = zipfile.ZipFile(os.path.join(PIPE, 'olomouc', 'data', 'raw', 'gtfs', '2026-12-11', 'gtfs.zip')); rd = lambda f: csv.DictReader(io.TextIOWrapper(z.open(f), encoding='utf-8-sig')); d8 = DAY.strftime('%Y%m%d')
on = {r['service_id'] for r in rd('calendar.txt') if r[DAY.strftime('%A').lower()] == '1' and r['start_date'] <= d8 <= r['end_date']}
for r in rd('calendar_dates.txt'):
    if r['date'] == d8: (on.add if r['exception_type'] == '1' else on.discard)(r['service_id'])
rt = {r['route_id']: r['route_short_name'] for r in rd('routes.txt')}; nm = {r['stop_id']: full(r['stop_name']) for r in rd('stops.txt')}; tr = {r['trip_id']: rt[r['route_id']] for r in rd('trips.txt') if r['service_id'] in on}; st = collections.defaultdict(list)
mi = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
for r in rd('stop_times.txt'):
    if r['trip_id'] in tr: st[r['trip_id']].append((int(r['stop_sequence']), nm[r['stop_id']], mi(r['arrival_time']), mi(r['departure_time'])))
for k, v in st.items():
    if int(tr[k]) < 50: T[tr[k]].append((k.split('_')[1], [x[1:] for x in sorted(v)]))
J = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-22', 'JDF_bus.zip'))     # 61, ARRIVA: licence 895061, one file in the export
for n in J.namelist():
    raw = J.read(n)
    if not zipfile.is_zipfile(io.BytesIO(raw)): continue
    y = zipfile.ZipFile(io.BytesIO(raw)); f = lambda x: [r for r in csv.reader(io.StringIO(y.read(x).decode('cp1250').replace(';\r\n', '\r\n')))] if x in y.namelist() else []
    if not any(r[0] == '895061' for r in f('Linky.txt')): continue
    na = {r[0]: r for r in f('Zastavky.txt')}; ok = {r[1] for r in f('Spoje.txt') if not ({'2', '8'} & set(r[2:12]))}     # not the Sunday (2 = +) and Saturday (8 = 6) trips
    by = collections.defaultdict(list)
    for r in f('Zasspoje.txt'):
        if r[1] in ok and (r[10].isdigit() or r[11].isdigit()): c = lambda s: int(s[:2]) * 60 + int(s[2:]); by[r[1]].append((int(r[2]), r[3], c(r[10] if r[10].isdigit() else r[11]), c(r[11] if r[11].isdigit() else r[10])))
    for k, v in by.items():
        v.sort(reverse=int(k) % 2 == 0); T['61'].append((k, [({'Tržnice plocha': 'Tržnice, plocha', 'aut.nádr.podchod': 'Autobusové nádraží podchod'}.get(na[s][3], na[s][3]) if na[s][3] and na[s][1] == 'Olomouc' else 'Holice' if na[s][2] == 'Holice' else 'Velký Týnec, Vsisko, Olympia', a, d) for _, s, a, d in v]))
# shortest real turn of the same vehicle: {(line, stop): min}
TURN = {}; cs = collections.defaultdict(list)
for L, ts in T.items():
    for c, t in ts: cs[(c[1:], c[0]) if len(c) == 3 else ('3', c[0]) if L == '5' and len(c) == 2 else (L, c)].append((t[0][2], t[-1][1], t[0][0], t[-1][0], L))
for a in cs.values():
    a.sort()
    for x, y in zip(a, a[1:]):
        if 780 <= x[1] < 1140 and x[3] == y[2] and y[0] >= x[1]: TURN[(y[4], y[2])] = min(TURN.get((y[4], y[2]), 9), y[0] - x[1])
def ride(L, stops):
    """median minutes from the first stop to each of the list, over the real trips 13-19 that call at exactly this list, else at all of it in order"""
    R = []
    for _, t in T[L]:
        ns = [x[0] for x in t]
        for i in [i for i, x in enumerate(ns) if x == stops[0]]:
            o = [0]; j = i
            for s in stops[1:]:
                j = next((k for k in range(j + 1, len(ns)) if ns[k] == s), None)
                if j is None: break
                o.append(t[j][1] - t[i][2])
            if j is not None and len(o) == len(stops): R.append((ns[i:j + 1] != stops, not 780 <= t[i][2] < 1140, o))
    if not R: return None
    b = min(x[:2] for x in R); R = [x[2] for x in R if x[:2] == b]; return [round(statistics.median(r[k] for r in R)) for k in range(len(stops))]
# ---- the cards
arts = {m.group(1): PAGE[m.start():PAGE.index('</article>', m.start())] for m in re.finditer(r'<article class="card[^"]*" id="([^"]+)"', PAGE)}; seen = collections.defaultdict(list); served = set(); nr = tot = 0; TY = collections.defaultdict(list); SHORT = collections.defaultdict(list); l_untimed = lambda cid: cid in ('line-31',)
for cid, a in arts.items():
    if cid.startswith('depot'): continue
    tram = cid[0] == 'l' and not cid.startswith('line-'); need = int(tx(re.search(r'<div class="cnt"><b>(.*?)</b>', a).group(1))); used = re.findall(r'<li class="v (?:seen|added)"><span class="num veh" data-v="([^"]*)"', a); tot += need
    if len(used) != need: fail(cid, 'vehicles', len(used), 'need', need)
    for u in used:
        for c in filter(None, u.split('+')): seen[c].append(cid)
    rows = []; sim = ''
    for t in re.findall(r'<table class="st2">[\s\S]*?</table>', a):
        for r in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', t)[1:]:
            c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', r)
            if len(c) == 1: sim = tx(c[0]); continue
            e = tx(re.sub(r'<small[\s\S]*?</small>', '', c[0])); note = tx(' '.join(re.findall(r'<small>([\s\S]*?)</small>', c[0]))); num = lambda h: [int(x) for x in re.findall(r'\d+', re.sub(r'<small[\s\S]*?</small>', '', h))]
            e = re.sub(r'^\d+ (?=\D+ →)', '', e) if tram else re.sub(r' \+ .*$', '', e); o, d = e.split(' → '); ev = num(c[1])[0]; ty = num(c[2]) + num(c[3]); sh = 1 if 'loop · 1 min' in note or 'turn −1' in note else 0
            assert all(v < ev for v in ty) and len(ty) <= 8 and 1440 % ev == 0, (cid, e)
            rows.append(dict(sim=sim, o=full(o), d=full(d), ev=ev, real=[(v + 60 + sh) % ev for v in ty], typed=ty, sh=sh)); nr += 1
    blocks = [[tx(x) for x in re.findall(r'<li>([\s\S]*?)</li>', b)] for b in re.findall(r'<div class="stops">([\s\S]*?)</div>', a)]; k = 0; total = 0
    sims = list(dict.fromkeys(r['sim'] for r in rows)); assert len(blocks) == len(sims), (cid, len(blocks), sims)
    for s, b in zip(sims, blocks):
        R = [r for r in rows if r['sim'] == s]; L = s if s in T else re.match(r'(?:line-|l)(\d+)', cid).group(1); cut = []; ln = L; joined = 'everyone gets off' not in b[-1]
        b = [re.sub(r' \(everyone gets off\)', '', x) for x in b]; seq = []; lines = []
        for x in b:
            m = re.search(r' \(numbered (\d+) from here\)', x); ln = m.group(1) if m else ln; seq.append(re.sub(r' \(numbered \d+ from here\)', '', x)); lines.append(ln)
        served |= set(seq); p = 0
        for r in R:                                     # where each row's stop comes in the list
            q = next(i for i in range(p, len(seq)) if seq[i] == r['o'] and (i == 0 or i >= p) and (r['o'] != R[0]['o'] or i != 0 or p == 0)); cut.append(q); p = q + 1
        t0 = None; legs = []
        for i, r in enumerate(R):
            e = cut[i + 1] if i + 1 < len(R) else len(seq); part = seq[cut[i]:e] + ([seq[cut[i + 1]]] if i + 1 < len(R) else [seq[0]] if joined else []); l = lines[cut[i]]
            o = ride(l, part); r['line'] = l
            if o is None:                               # turns round on the way without a time (27 Globus, 31 Sigma and Týneček)
                h = next((j for j in range(len(part) - 2, 0, -1) if ride(l, part[:j + 1]) and ride(l, part[j:])), None)
                if h is None: fail(cid, r['o'], 'the list is on no real trip', part); continue
                x, y = ride(l, part[:h + 1]), ride(l, part[h:]); o = x + [x[-1] + w for w in y[1:]]
            legs.append((r, part, o))
            for m in (m for m in range(660, 1200) if m % r['ev'] in r['real']):
                for x, y, w in zip(part, part[1:], o): TY[(l, x, y)].append(m + w)
            if V:
                W = sorted(t[j][2] for _, t in T[l] for j in range(len(t) - 1) if t[j][0] == part[0] and part[1] == t[j + 1][0] and 840 <= t[j][2] < 1080)
                print(f'  {cid} {l} {r["o"]} → {r["d"]}: every {r["ev"]}, typed {r["typed"]} = {" ".join(hm(m) for m in range(900, 1020) if m % r["ev"] in r["real"])} | real, all ends, 14-18: ' + ' '.join(hm(w) for w in W))
        if len(legs) != len(R): continue
        P = math.lcm(*[r['ev'] for r in R]); spent = 0; taken = collections.Counter()
        for i, (r, part, o) in enumerate(legs):
            nx = legs[(i + 1) % len(legs)][0]; thr = nx['sh'] == 0 and not tram; lay = 0 if thr else min(2, TURN.get((nx['line'], nx['o']), 2))
            for m in (m for m in range(P) if m % r['ev'] in r['real']):
                d = next(x for x in range(m + o[-1] + lay, m + o[-1] + lay + nx['ev'] + 1) if x % nx['ev'] in nx['real']); spent += d - m; taken[(i, d % P)] += 1
                if thr or nx['o'] != r['d'] and l_untimed(cid): continue
                real = [t[j][1] - t[k][2] for _, t in T[r['line']] for k in range(len(t)) if t[k][0] == part[0] and 870 <= t[k][2] < 1050 and min((t[k][2] - m) % P, (m - t[k][2]) % P) <= 5
                        for j in range(k + 1, len(t)) if t[j][0] == part[-1] and j == len(t) - 1]
                turn = (d - m - max(real)) if real else d - m - o[-1]
                if min(turn, d - m - o[-1]) < 2: SHORT[(re.sub(r'^(?:line-|l)', '', cid), nx['o'])].append((hm((m + 960 - 960 % P) if P <= 60 else m), min(turn, d - m - o[-1])))
        if max(taken.values()) > 1: fail(cid, s, 'two vehicles for one slot', [k for k, v in taken.items() if v > 1])
        n = spent / P
        total += round(n, 2)
        if V: print(f'    {cid} {s}: {n:.2f} vehicles')
    if abs(total - need) > .01: fail(cid, 'needs', total, 'by its slots, the card has', need)
for c, x in seen.items():
    if len(x) > 1: fail('vehicle twice', c, x)
said = tx((re.search(r'<li><b>Short turns:</b>([\s\S]*?)</li>', PAGE) or [0, ''])[1])
for (c, o), v in SHORT.items():
    if V: print(f'  short turn: {c} at {o}: {sorted(set(x for _, x in v))} min')
    if not re.search(rf'\b{re.escape(c)} at {re.escape(o.split(",")[0])}', said): fail('short turn not named under To check:', c, 'at', o, v)
for c, o in re.findall(r'(\d+) at (\w+)', said):
    if not any(k[0] == c and k[1].startswith(o) for k in SHORT): fail('To check names a short turn the slots do not have:', c, o)
# service on every stretch of a line: fewer typed than real 15-17, and in the busiest two hours of 13-18 where that is not 15-17
RL = collections.defaultdict(list); cnt = lambda W, x: sum(1 for w in W if x <= w < x + 120); less = collections.defaultdict(list)
for L, ts in T.items():
    for _, t in ts:
        for x, y in zip(t, t[1:]): RL[(L, x[0], y[0])].append(x[2])
for (L, x, y), W in RL.items():
    if L in LEFT or (L, x, y) not in TY: continue          # a stretch only another route of the line takes: see the card's "not this variant"
    b = max(((cnt(W, h), -abs(h - 900), h) for h in range(780, 961, 5))); t9 = cnt(TY[(L, x, y)], 900); tb = cnt(TY[(L, x, y)], b[2])
    if t9 < cnt(W, 900) - 1 or tb < b[0] - 1: less[(L, cnt(W, 900), t9, b[0], hm(b[2]), tb)].append(f'{x} > {y}')
for k, v in sorted(less.items(), key=lambda q: int(q[0][0])):
    why = KNOWN.get((k[0], v[0])) or (KNOWN.get((k[0], '')) if k[2] >= k[1] else None)
    if not why or V: (fail if not why else print)(f'  line {k[0]}: 15-17 real {k[1]} typed {k[2]}; from {k[4]} real {k[3]} typed {k[5]}:', '; '.join(v[:4]), f'and {len(v) - 4} more' if len(v) > 4 else '', why or '')
srv = {x[0] for L, ts in T.items() for _, t in ts for x in t if 780 <= x[2] < 1140}
if srv - served: fail('stops served 13-19 on no card', sorted(srv - served))
BUILD = os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-custom-czech-pak128/build'); packs = set(os.listdir(BUILD))
objs = {x for x in re.findall(r'\bVZ-[A-Za-z]+-[\w-]+(?:\.pak)?', re.sub(r'<script[\s\S]*?</script>', '', PAGE)) if x not in packs and not x.endswith('.pak')}
have = {m for d in packs if any(d.startswith('-'.join(x.split('-')[:2]) + '-') for x in objs) for f in glob.glob(os.path.join(BUILD, d, '*.dat')) for m in re.findall(r'^name=(\S+)', open(f, encoding='utf-8', errors='ignore').read(), flags=re.M)}
if objs - have: fail('objects not in the checkout', sorted(objs - have))
# every stop of the page is in the save, under its own name or the one the page gives, or named as not in the game
SAVE = os.path.join(PIPE, 'local-rail', 'data', 'raw', 'save', '2026-12-22', 'full_export.json')
if os.path.exists(SAVE):
    nz = lambda x: re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFD', x).encode('ascii', 'ignore').decode().lower()).strip(); G = set()
    for q in json.load(open(SAVE, encoding='utf-8'))['stops']:
        for x in q['name'].split(' / '): x = re.sub(r'\[[^\]]*\]|<[^>]*>|\([^)]*\)', '', x).strip(); G |= {nz(x), nz(re.sub(r'^Olomouc[,-]\s*', '', x))}
    para = tx(re.search(r'<b>Stops with another name in the game:</b>([\s\S]*?)</p>', PAGE).group(1)); al = {nz(x.split(' = ')[1]): nz(x.split(' = ')[0]) for x in para.split('; the stops of Horka')[0].split('; ')}
    for x in sorted(served):
        k = nz(x); h = 'horka nad moravou' + k[5:] if k == 'horka' or k.startswith('horka ') else k
        if not ({k, al.get(k, k), h, h.replace('sedlisko', 'sedisko')} & G) and x not in para.split('Not in the game yet:')[1]: fail('stop not in the save and not named', x)
    for a_ in al.values():
        if a_ not in G and 'horka' not in a_: fail('the game has no stop', a_)
ids = re.findall(r'\sid="([^"]+)"', PAGE); dup = {x for x in ids if ids.count(x) > 1}; links = set(re.findall(r'href="#([^"]+)"', re.sub(r'<script[\s\S]*?</script>', '', PAGE))) - set(ids)
if dup or links: fail('ids', dup, 'links to nothing', links)
print(len(arts) - 1, 'cards,', nr, 'rows,', tot, 'vehicles,', len(served), 'stops,', len(objs), 'objects;', 'FAILED ' + str(bad) if bad else 'all good')

"""The checks of the Havířov and Karvinsko · Orlovsko · Havířovsko pages (22 Dec 2026):  python3 kraj/hko_check.py [havirov] [karvinsko] [--table] [--trips]
check.py skips cards drawn by an adapter; this is the proof for them. Reads both sheets (pipeline/havirov-karvina-orlova/havirov and pipeline/karvinsko).
Design: every real trip leaving 12:00-20:00 (its line, direction and real last stop) against the typed departures, the legs without a timetable
included (the bus passes them when it arrives); typed against real departures each way; every stop served 13:00-19:00 on a line, in each direction;
the buses of every Simutrans line counted again; every-480 lines at most 4 rows, 6 with a through join; a change of number only where the timetable
says "bez přestupu" (Navaznosti) or in SWITCHING.
Page: the typed values are the sheet's; every line shows exactly the buses of the kraj-wide handout (hko_buses.py), as many as it needs, no bus twice; stop lists; the coach cards (karvinsko_coaches.py): values, need, stops, vehicles, objects; the change-list entries of the six old
Ostrava cards. far() and ghosts() also write the pages' To check lists (havirov_spec.py, karvinsko_spec.py).  --table: rows, slots, buses, trips."""
import collections, html, json, os, re, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(PIPE, 'karvinsko', 'authoring'))
from hko_lines import nm
hm = lambda t: '%d:%02d' % (round(t) // 60 % 24, round(t) % 60)
FOLD = {'havirov': 'havirov-karvina-orlova/havirov', 'karvinsko': 'karvinsko'}
S, T, C, PAGE = {}, {}, {}, {}
for pg, f in FOLD.items():
    D = os.path.join(PIPE, f, 'data', 'derived'); x = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); x.pop('_coverage'); S.update(x); PAGE.update({L: pg for L in x})
    CF = json.load(open(os.path.join(PIPE, f, 'config.json'), encoding='utf-8'))
    for L, v in x.items():
        for s, c in zip(v['sim'], CF['lines'][L]['sim']):
            for g, h in zip(s['legs'], c['legs']): g['empty'], g['through'], g['fill'] = bool(h.get('empty')), bool(h.get('through')), h.get('fill', [])
    for L, tr in json.load(open(os.path.join(D, 'trips.json'), encoding='utf-8')).items(): T[L] = [dict(sp=t['sp'], lic=t['lic'], st=[nm(q) for q in t['stops']], tm=t['times']) for t in tr]
    C.update(json.load(open(os.path.join(D, 'line_class.json'), encoding='utf-8')))
POD = {'Havířov, Podlesí, Těšínská', 'Havířov, Podlesí, autobusové nádraží'}; eq = lambda s: 'Podlesí' if s in POD else s
CARRY = {'409': ['403'], '414': ['410'], '513': ['514', '520'], '520': ['513'], '501': ['504'], '534': ['535'], '535': ['534'], '503': ['504']}      # lines whose trips another card's line also stands for (said on the cards)
SWITCHING = {'442 + 441': 'the same buses did it on 20 Oct 2026 (15:05 → 15:47, 14:40 → 15:17, 15:40 → 16:17 at Podlesí)', '401 + 406': 'on 20 Oct 2026 13 buses turned from 406 to 401 at Pašůvka and 12 from 401 to 406 at Prostřední Suchá after 12:00', '514 + 520': 'the same buses did it on 20 Oct 2026 (15:11 → 15:30, 17:16 → 17:30, 19:16 → 19:25 at Staré Město)', '535': 'the real 534 at :25'}
RING = {'511', '512', '516', '518', '519'}
PARTS = {'418': 'seven real runs one way are parts of the road, the whole way is driven twice'}      # fewer typed than real, on purpose
_o = {}
def off(l, a, z):
    k = (l, a, z)
    if k not in _o:
        v = []
        for t in T.get(l, []):
            if a in t['st'] and z in t['st'][t['st'].index(a) + 1:]: i = t['st'].index(a); v.append(t['tm'][t['st'].index(z, i + 1)] - t['tm'][i])
        _o[k] = statistics.median(v) if v else None
    return _o[k]
LEGS = collections.defaultdict(list)
for L, x in S.items():
    for s in x['sim']:
        lg = s['legs']; P = s['every']; dep = [None if g['untimed'] else list(g['real']) for g in lg]
        for _ in lg:
            for i, g in enumerate(lg):
                if dep[i] is None and dep[i - 1] is not None: dep[i] = [(d + lg[i - 1]['rt']) % P for d in dep[i - 1]]
        for i, g in enumerate(lg):
            g['dep'] = dep[i]
            if g['empty']: continue
            st = g['stops']; of = []
            for j, q in enumerate(st):
                o = 0 if j == 0 else next((v for l in g['lines'] if (v := off(l, st[0], q)) is not None), None)
                of.append(g['rt'] * j / max(1, len(st) - 1) if o is None else o)
            for l in dict.fromkeys(g['lines']): LEGS[l].append(dict(sim=s['name'], card=L, g=g, P=P, dep=dep[i], of=of))
def cands(L, t):
    """every typed departure that could stand for a real trip: [dict(dev, sim, at, end, start, road)]"""
    c = []
    for l in [L] + CARRY.get(L, []):
        for x in LEGS.get(l, []):
            st = x['g']['stops']; com = [q for q in t['st'] if q in st]
            if len(com) < 2: continue
            a = com[0]; ia = st.index(a); i = t['st'].index(a)
            if not [q for q in t['st'][i + 1:] if q in st[ia + 1:]]: continue
            for d in x['dep']:
                dv = (d + x['of'][ia] - t['tm'][i] + x['P'] / 2) % x['P'] - x['P'] / 2
                c.append(dict(dev=dv, sim=x['sim'], at=t['tm'][i] + dv - x['of'][ia], fr=st[0], end=eq(t['st'][-1]) in {eq(q) for q in st[ia + 1:]}, start=eq(t['st'][0]) in {eq(q) for q in st},
                              road=len({q for q in t['st'] if q in st[ia:]}) / len(set(t['st'])), own=l == L))
    return c
KEY = lambda x: (abs(x['dev']) > 10, not x['start'], abs(x['dev']) - 20 * x['road'])
def slot(L, t):
    """the typed departure that stands for a real trip, or None"""
    c = cands(L, t); good = [x for x in c if x['end']]
    if good and min(abs(x['dev']) for x in good) > 10:                 # the bus of this very minute runs on to another end (502 at 14:30, 582 after 17:36)
        same = [x for x in c if not x['end'] and abs(x['dev']) <= 5 and x['road'] >= .6]
        if same: good = []; c = same
    if not good: return dict(min(c, key=lambda x: abs(x['dev'])), end=False) if c else None
    x = min(good, key=KEY)                                        # late: the bus near it joins the road later although another row of the line leaves its first stop (441 at 12:04)
    return dict(x, late=not x['start'] and any(y['start'] for y in good))
OK = lambda x: bool(x and x['end'] and abs(x['dev']) <= 10 and not x.get('late'))
ON_ROUND = {('520', 762), ('520', 1002)}      # 520 Fryštát 12:42 and 16:42: the bus of Staré Město :30 passes Fryštát at :42 and goes round; the stop comes twice, so slot() cannot see it
def slot_(L, t): return dict(dev=0, sim='514 + 520', at=t['tm'][0], end=True, start=True, road=1, own=True, fr=t['st'][0]) if (L, t['tm'][0]) in ON_ROUND else slot(L, t)
ON = lambda L: L in LEGS or L in CARRY
ROWS = [(L, t, slot_(L, t)) for L in sorted(T) for t in T[L] if 720 <= t['tm'][0] < 1200 and ON(L)]
CARD_PAGE = {l: PAGE[x['card']] for l, v in LEGS.items() for x in v}      # 406 has no card of its own: it is on card 401
def own():
    """{(Simutrans line, entry, clock)}: the typed departures that have a real bus of their own within 10 minutes, one real bus for each"""
    c = []
    for L in sorted(T):
        if not ON(L): continue
        for i, t in enumerate(T[L]):
            if not 700 <= t['tm'][0] < 1220: continue
            if (L, t['tm'][0]) in ON_ROUND: continue
            c += [(KEY(x), L, i, (x['sim'], x['fr'], round(x['at']))) for x in cands(L, t) if x['end'] and abs(x['dev']) <= 10]
    done, used = set(), set()
    for _, L, i, s in sorted(c, key=lambda z: (z[0], z[1], z[2])):
        if (L, i) in done or s in used: continue
        done.add((L, i)); used.add(s)
    return used
OWN = own()
def far(page):
    """{card line: [text]}: the real buses of 12:00-20:00 more than 10 minutes from any typed departure of their line, or that run on in the game to another end"""
    out = collections.defaultdict(list)
    for L, t, x in ROWS:
        if CARD_PAGE.get(L, 'havirov') != page: continue
        if OK(x): continue
        out[L].append((t['tm'][0], t['st'][0], hm(t['tm'][0]) + ('' if x and x['end'] else f' (to {t["st"][-1]})')))
    return out
def ghosts(page):
    """{Simutrans line: [(entry, [clock text], typed departures)]}: typed departures 12:00-20:00 without a real bus of their own within 10 minutes (OWN)"""
    out = {}
    for L, x in S.items():
        if PAGE[L] != page: continue
        for s in x['sim']:
            for g in s['legs']:
                if g['untimed']: continue
                P = s['every']; al = [t['d'] for t in g['trips']]; r = []
                fl = {(int(v.split(':')[0]) * 60 + int(v.split(':')[1])) % P for v in g['fill']}; slots = [t for t in range(720, 1200) if t % P in g['real']]
                for t in slots:
                    if any((s['name'], g['fr'], t + k) in OWN for k in (-1, 0, 1)): continue
                    o = [d for d in al for k in (-960, -480, 480, 960) if abs(t + k - d) <= 3]
                    r.append(hm(t) + (' (the bus coming back)' if t % P in fl else f' (the real {hm(o[0])})' if P >= 240 and o else ''))
                if r: out.setdefault(s['name'], []).append((g['fr'], r, len(slots)))
    return out
def twins(page):
    """[(Simutrans line, entry, [clock])]: an every-480 / 240 departure within 3 minutes of one of an interval line of the same number at the same stop"""
    out = []
    iv = [(s['name'], g) for L, x in S.items() if PAGE[L] == page for s in x['sim'] if s['every'] < 240 for g in s['legs'] if not g['untimed']]
    for L, x in S.items():
        if PAGE[L] != page: continue
        for s in x['sim']:
            if s['every'] < 240: continue
            for g in s['legs']:
                if g['untimed']: continue
                fam = set(g['lines']) | {y for l in g['lines'] for y in CARRY.get(l, [])}
                r = {}
                for t in range(720, 1200):
                    if t % s['every'] not in g['real']: continue
                    for n, h in iv:
                        if h['fr'] == g['fr'] and set(h['lines']) & fam and any((t + k) % next(q['every'] for z in S.values() for q in z['sim'] if q['name'] == n) in h['real'] for k in range(-3, 4)): r.setdefault(n, []).append(hm(t))
                for n, v in r.items(): out.append((s['name'], n, g['fr'], v))
    return out
def thin_stops(page):
    """[(stop, real, typed)]: stops with fewer typed than real buses 12:00-20:00, all lines of both sheets and both directions together"""
    r, y, pg = collections.Counter(), collections.Counter(), collections.defaultdict(set)
    for L, tr in T.items():
        for t in tr:
            for q, m in dict(zip(t['st'], t['tm'])).items():
                if 720 <= m < 1200: r[q] += 1; pg[q].add(CARD_PAGE.get(L, 'havirov'))
    for l, v in LEGS.items():
        for x in v:
            if l != x['g']['lines'][0]: continue
            st = x['g']['stops']
            for i, q in enumerate(st):
                if q not in st[:i]: y[q] += sum(1 for d in x['dep'] for t in range(int(round(d + x['of'][i])) % x['P'], 1440, x['P']) if 720 <= t < 1200)
    return sorted((q, r[q], y[q]) for q in r if y[q] < r[q] and page in pg[q])
def way(L, g):
    if L in RING: return 1
    c = 0; st = g['stops']
    for t in T.get(L, []):
        ix = [st.index(q) for q in dict.fromkeys(t['st']) if q in st]
        if len(ix) > 1: u = sum(z > a for a, z in zip(ix, ix[1:])); c += (1 if t['sp'] % 2 else -1) * (1 if u * 2 > len(ix) - 1 else -1)
    return 1 if c >= 0 else 0
def rate():
    """{line: ([real back, out], [typed back, out])} 12:00-20:00"""
    r = collections.defaultdict(lambda: [0, 0]); y = collections.defaultdict(lambda: [0, 0])
    for L, t, _ in ROWS: r[L][1 if L in RING else t['sp'] % 2] += 1
    for L, v in LEGS.items():
        for x in v:
            if L == x['g']['lines'][0]: y[L][way(L, x['g'])] += sum(1 for d in x['dep'] for t in range(int(round(d)) % x['P'], 1440, x['P']) if 720 <= t < 1200)
    return r, y
def need(s, least=3):
    """the buses of a Simutrans line counted from its slots: arrivals matched to departures at every timed entry, turns of at least 2 minutes (1 where the real bus does it)"""
    lg = s['legs']; k = next(i for i, g in enumerate(lg) if not g['untimed']); lg = lg[k:] + lg[:k]; P = s['every']; runs = []
    for g in lg:
        if g['untimed']: runs[-1]['rt'] += g['rt']; runs[-1]['to'] = g['to']
        else: runs.append(dict(fr=g['fr'], to=g['to'], rt=g['rt'], dep=g['real'], lay=g['lay']))
    tot = 0; low = 99
    for i, r in enumerate(runs):
        nx = runs[(i + 1) % len(runs)]; ly = min(least, nx['lay']) if r['to'] == nx['fr'] else 3; tot += r['rt'] * len(r['dep'])
        a = sorted((d + r['rt']) % P for d in r['dep']); z = sorted(nx['dep'])
        if len(a) != len(z): return None, None
        def w(k):
            o = []
            for i_, v in enumerate(a):
                q = (z[(i_ + k) % len(z)] - v) % P
                while q < ly: q += P
                o.append(q)
            return o
        b = min((w(k) for k in range(len(z))), key=sum); tot += sum(b); low = min(low, *b)
    return round(tot / P), low
def cover():
    on = set(); pr = set()
    for v in LEGS.values():
        for x in v:
            st = x['g']['stops']; on |= set(st)
            for i, a in enumerate(st): pr |= {(a, z) for z in st[i + 1:i + 4]}
    srv = collections.defaultdict(set); one = collections.defaultdict(set)
    for L, tr in T.items():
        for t in tr:
            for i, (q, m) in enumerate(zip(t['st'], t['tm'])):
                if not 780 <= m < 1140: continue
                srv[q].add(L)
                if q in on and not (any((q, n) in pr for n in t['st'][i + 1:i + 4]) or any((p, q) in pr for p in t['st'][max(0, i - 3):i])): one[q].add(f'{L} {hm(m)}')
    return srv, on, one

if __name__ == '__main__':
    a_ = [x for x in sys.argv[1:] if not x.startswith('--')] or ['havirov', 'karvinsko']; bad = 0
    def fail(*x):
        global bad; bad += 1; print('  FAIL', *x)
    # ---- design
    n = collections.Counter('ok' if OK(x) else 'joins later' if x and x.get('late') and abs(x['dev']) <= 10 else 'other end' if not x or not x['end'] else 'over 10 min' if abs(x['dev']) <= 30 else 'over 30 min' for _, _, x in ROWS)
    print('real trips leaving 12:00-20:00:', len(ROWS), dict(n))
    for L, t, x in ROWS:
        if not x or not x['end'] or abs(x['dev']) > 30: print('  LOOK', L, hm(t['tm'][0]), t['st'][0], '→', t['st'][-1], x and (x['sim'], hm(x['at']), round(x['dev'])))
        elif '--trips' in sys.argv: print('  ', L, hm(t['tm'][0]), t['st'][0], '→', t['st'][-1], '|', x['sim'], hm(x['at']), round(x['dev']))
    r, y = rate()
    for L in sorted(r):
        grp = sorted({L} | {k for k, v in CARRY.items() if L in v} | set(CARRY.get(L, []))); rr = [sum(r[g][k] for g in grp) for k in (0, 1)]; yy = [sum(y[g][k] for g in grp) for k in (0, 1)]
        if (y[L][0] < r[L][0] or y[L][1] < r[L][1]):
            print('  fewer typed than real on', L, 'real', r[L], 'typed', y[L], '| with', '/'.join(grp), rr, yy)
            if sum(yy) < sum(rr) and L not in PARTS: fail('thin', grp, rr, yy)
    NB = set()
    for L, tr in S.items():
        for s in tr['sim']:
            nb = len({g['lines'][0] for g in s['legs']}); rows = len(s['legs'])
            if s['every'] >= 240 and rows > (6 if any(g['through'] for g in s['legs']) else 4): fail('rows', s['name'], rows)
            if nb > 1 and not all(g['through'] or s['legs'][i - 1]['through'] or s['legs'][i - 1]['lines'][0] == g['lines'][0] or s['name'] in SWITCHING or s['name'] == '366 + 365 + 465' or g['empty'] for i, g in enumerate(s['legs'])): fail('number changes without a through note', s['name'])
            nd, low = need(s)
            if nd != s['need']: fail('need', s['name'], 'sheet', s['need'], 'counted', nd)
            if low is not None and low < 2: print('  turn of', low, 'min:', s['name'])
            for g in s['legs']:
                if any(not 0 <= v < s['every'] for v in g['set']) or len(g['set']) > 8: fail('offset', s['name'])
                if not g['untimed'] and sorted((v - 61) % s['every'] for v in g['real']) != sorted(g['set']): fail('offset is not real - 61', s['name'])
    srv, on, one = cover()
    print('stops served 13:00-19:00:', len(srv), '| on a line:', len(set(srv) & on), '| in one direction only:', {q: sorted(v) for q, v in one.items()})
    TF = json.load(open(os.path.join(HERE, 'data', 'tfj_stops.json'), encoding='utf-8')); away = {z: k for k, v in TF.items() for g in v if not g['untimed'] for z in g['stops']}      # rows of Frýdecko · Těšínsko
    for q in sorted(set(srv) - on):
        if q in away: print('  on Frýdecko · Těšínsko:', q, away[q], sorted(srv[q]))
        else: fail('stop on no line', q, sorted(srv[q]))
    print('stops with fewer typed than real buses 12:00-20:00:', {p: [f'{q} {b}/{a}' for q, a, b in thin_stops(p)] for p in FOLD})
    print('Simutrans lines', {p: sum(len(x['sim']) for L, x in S.items() if PAGE[L] == p) for p in FOLD}, 'buses', {p: sum(s['need'] for L, x in S.items() if PAGE[L] == p for s in x['sim']) for p in FOLD})
    if '--table' in sys.argv:
        for L in sorted(S):
            print(f"{L}: real {r[L][1]} / {r[L][0]}, typed {y[L][1]} / {y[L][0]} | " + '; '.join(f"{s['name']} every {s['every']}, {sum(not g['untimed'] for g in s['legs'])} timed rows of {len(s['legs'])}, {sum(len(g['set']) for g in s['legs'])} slots, {s['need']} buses" for s in S[L]['sim']))
    # ---- pages
    import build as b, hko_buses as hb
    def cards(page): return {m.group(1): b.element(page, m.start(), 'article') for m in re.finditer(r'<article\b[^>]*\bid="([^"]+)"[^>]*>', page)}
    V = {}
    for name in a_:
        sp = json.load(open(os.path.join(HERE, 'sheets', name + '.json'), encoding='utf-8')); page = open(os.path.join(b.ROOT, sp['output']), encoding='utf-8').read(); cd = cards(page); k = co = 0; src = collections.Counter(); CO = json.load(open(os.path.join(HERE, 'data', 'karvinsko_coaches.json'), encoding='utf-8'))['cards']
        for w in ('Changed since the sheet of 20 Oct', 'not needed from 15 Dec', 'park it', 'coordinator', 'undefined', 'None', 'no bus picked yet', 'chosen: not seen'):
            if w in b.text_of(re.sub(r'<!--lineno-->[\s\S]*?<!--/lineno-->', '', page)): fail(name, 'text left over:', w)          # None is a button of the Board tab in the Line number blocks
        for g in sp['groups']:
            for cc in g['cards']:
                if not cc[0].startswith('%'): continue
                cid = cc[1]; a = cd.get(cid); k += 1
                if a is None: fail(name, cid, 'card missing'); continue
                nd = int(b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', a).group(1))); lis = re.findall(r'<li class="v[^>]*>[\s\S]*?</li>', a)
                if len(lis) != nd: fail(cid, len(lis), 'vehicles shown', nd, 'needed')
                for v in re.findall(r'data-v="([^"]+)"', a):
                    v = html.unescape(v)
                    if v in V: fail('bus twice', v, V[v], cid)
                    V[v] = cid
                sl = [int(x) for x in re.findall(r'Stops to build, in order \((\d+)\)', a)]
                if g['mode'] == 'coach':
                    if not sl: fail(cid, 'no stops')
                    x = CO[cid]; src.update(v['src'] for v in x['vehicles']); P = x['every']; co += 1
                    if [html.unescape(v) for v in re.findall(r'data-v="([^"]+)"', a)] != [v['num'] for v in x['vehicles']] or len(x['vehicles']) != nd: fail(cid, 'coaches are not those of the data')
                    legs = [dict(untimed=False, fr=x['ends'][i], to=x['ends'][1 - i], rt=x['rt'][i], real=[(o + 61) % P for o in x['typed'][i]], lay=x['lay']) for i in (0, 1)]
                    n_, low = need(dict(legs=legs, every=P), x['lay'])
                    if n_ != nd: fail(cid, 'need', nd, 'counted', n_)
                    for i in (0, 1):
                        if P == 480 and sorted((int(t.split(':')[0]) * 60 + int(t.split(':')[1]) - 61) % P for t in x['real'][i]) != sorted(x['typed'][i]): fail(cid, 'typed values are not the real minutes', x['real'][i], x['typed'][i])
                        if x['stops'][i][0] != x['ends'][i] or x['stops'][i][-1] != x['ends'][1 - i]: fail(cid, 'ends of the stop list')
                    rows = [[b.text_of(re.sub(r'<small[\s\S]*?</small>', '', q)) for q in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)] for tr in re.findall(r'<tr>([\s\S]*?)</tr>', re.search(r'<tbody>([\s\S]*?)</tbody>', a).group(1))]
                    if [(int(q[1]), [int(q[2])] + [int(v) for v in re.findall(r'\d+', q[3])]) for q in rows] != [(P, list(v)) for v in x['typed']]: fail(cid, 'typed values on the page')
                    st = [html.unescape(re.sub(r' <small>\(only this way\)</small>|<[^>]+>', '', z)) for z in re.findall(r'<li>(.*?)</li>', re.search(r'<ol>([\s\S]*?)</ol>', a).group(1))]
                    if x.get('export') and [html.unescape(re.sub(r'<[^>]+>', '', z)) for z in re.findall(r'<li>(.*?) <small>\(only this way\)</small></li>', a)] != [q for q in st if (q in x['stops'][0]) != (q in x['stops'][1])]: fail(cid, 'marks of the one-way stops')
                    if st != x['stops'][0][:-1] + x['stops'][1][:-1]: fail(cid, 'stop list on the page')
                    for v in x['vehicles']:
                        if not hb.pak(v)[1]: fail(cid, v['num'], 'has no object in the game:', v['pak'])
                    continue
                L = re.sub(r'\D', '', cid); sims = S[L]['sim']
                if len(sl) != len(sims) or any(x >= 256 for x in sl): fail(cid, 'stop lists', sl)
                bl = a.split('<div class="sched">')[1:]
                for s, h in zip(sims, bl):
                    r_ = hb.of(name, s['name'], s['need']); src.update(v['src'] for v in r_)
                    if [html.unescape(v) for v in re.findall(r'data-v="([^"]+)"', h)] != [v['num'] for v in r_]: fail(cid, s['name'], 'buses are not those of the handout')
                    rows = [[b.text_of(re.sub(r'<small[\s\S]*?</small>', '', q)) for q in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)] for tr in re.findall(r'<tr>([\s\S]*?)</tr>', re.search(r'<tbody>([\s\S]*?)</tbody>', h).group(1))]
                    got = [(int(q[1]), [int(q[2])] + [int(v) for v in re.findall(r'\d+', q[3])] if q[2] != '–' else []) for q in rows]
                    for (ev, vals), gg in zip(got, s['legs']):
                        full = sorted({(v + i * ev) % s['every'] for v in vals for i in range(s['every'] // ev)}) if ev else []
                        if full != sorted(gg['set']): fail(cid, s['name'], 'typed values', ev, vals, gg['set'])
                    if len(got) != len(s['legs']): fail(cid, s['name'], 'rows')
        if name == 'karvinsko':
            for l in ('l440', 'l441', 'l442', 'l531', 'l534', 'l535'):
                if f'id="chg-{l}"' not in page: fail('no change-list entry', l)
        if name == 'havirov' and any(L in cd for L in ('l406',)): fail('406 has a card of its own')
        if co: print('  ', co, 'coach cards: values, need, stops, vehicles and objects')
        print(name, k, 'cards of its own checked; vehicles', dict(src))
    print('FAILED' if bad else 'all good', bad)

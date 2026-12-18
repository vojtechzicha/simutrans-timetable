"""Checks of the Kladensko and Berounsko · Rakovnicko pages beyond check.py (17 Dec 2026):  python3 kraj/kladensko_check.py [kladensko] [berounsko-rakovnicko]

Every page:
- each moved card carries data-src = its source card and data-hash = that card's hash in the repo index (data/sheets.json), and its
  built state (register data/built.json against that hash) is counted: built / changed / not built;
- every card the plan gives the page (data/kraje.json) is on it, and no other moved card.
Kladensko's new cards (check.py skips them):
- town cards (%kladensko, town): every Simutrans line of pipeline/kladensko schedule.json is on its card with its rows (Every, Offset, Also at as
  typed: (real - 61) mod every, folded), its need and as many "to come" places, its stop list (fewer than 256 entries, the leg stops of the
  schedule in order) and the operator; every leg of a line has as many slots per interval as the line's other legs (both ends at the same rate);
  no real trip within 3 minutes of slots of two legs (pipeline audit-claims.txt, rule 1); two typed departures for one bus (rule 1b) only where
  config.json "doubles" declares them and both cards say so; every typed departure 13:00-19:00 with no real bus
  leaving that stop within 3 minutes (data/derived/ghosts.json, claims rule 2) is on To check;
- the coach card: its rows, need and stops as in data/kladensko_coaches.json."""
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, HERE)
import build as b
bad = 0
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)
K = json.load(open(os.path.join(b.REPO, 'data', 'kraje.json'), encoding='utf-8'))
def cards(page):
    out = {}
    for m in re.finditer(r'<article class="card[^"]*" [^>]*>', page):
        a = b.element(page, m.start(), 'article'); out[re.search(r'\bid="([^"]+)"', m.group(0)).group(1)] = (m.group(0), a)
    return out
for name in sys.argv[1:] or ['kladensko', 'berounsko-rakovnicko']:
    sp = json.load(open(os.path.join(HERE, 'sheets', name + '.json'), encoding='utf-8'))
    page = b.as_source(open(os.path.join(b.ROOT, sp['output']), encoding='utf-8').read()); C = cards(page)   # own register (18 Dec 2026): cards read as their sources
    ME = next(s for k in K['kraje'] for s in k['sheets'] if s['id'] == name)
    want = {(s, c) for s, c in ME['cards']}
    got = set(); state = collections.Counter(); marks = []
    for cid, (tag, a) in C.items():
        src = re.search(r'data-src="([^"#]+)#([^"]+)"', tag); hs = re.search(r'data-hash="([^"]+)"', tag)
        if not src or not hs: fail(name, cid, 'no data-src / data-hash'); continue
        slug, sc = src.group(1), src.group(2)
        if 'data-new="1"' in tag: state['new'] += 1; continue
        got.add((slug, sc))
        idx = b.IDX[slug]['lines']; h = next((l['hash'] for l in idx if l['id'] == sc), None)
        if h != hs.group(1): fail(name, cid, 'hash', hs.group(1), 'index', h)
        m = (b.REG.get(slug) or {}).get('lines', {}).get(sc)
        st = 'not built' if not m else 'built' if m['hash'] == h else 'changed'
        if b.REG.get(slug) is None: st = 'not recorded'
        state[st] += 1
        if m: marks.append(f'{sc} {st}')
    if want - got: fail(name, 'plan cards missing', sorted(want - got))
    if got - want: fail(name, 'cards not in the plan', sorted(got - want))
    print(name, len(C), 'cards:', dict(state), '| marked:', ', '.join(sorted(marks)))
    if name != 'kladensko': continue
    # ------------------------------------------------------------------ the town cards
    S = json.load(open(os.path.join(PIPE, 'kladensko', 'data', 'derived', 'schedule.json'), encoding='utf-8')); S.pop('_coverage')
    nrows = nstops = 0
    for L, x in S.items():
        if not x['sim']: continue
        tag, a = C.get('l-' + L, (None, None))
        if not a: fail('town card missing', L); continue
        need = int(b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', a).group(1)))
        if need != sum(y['need'] for y in x['sim']): fail(L, 'need', need)
        if 'ARRIVA CITY' not in b.text_of(re.search(r'<header>[\s\S]*?</header>', a).group(0)): fail(L, 'operator not named')
        if a.count('<div class="num">to come</div>') != need: fail(L, 'places to come', a.count('<div class="num">to come</div>'), need)
        blocks = re.findall(r'<div class="sched">[\s\S]*?(?=<div class="sched">|<p class="brsub">)', a)
        if len(blocks) != len(x['sim']): fail(L, 'Simutrans lines on the card', len(blocks), len(x['sim']))
        for y, blk in zip(x['sim'], blocks):
            if y['name'] not in b.text_of(re.search(r'<h4>(.*?)</h4>', blk).group(1)): fail(L, 'block order', y['name'])
            raws = [re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr) for tr in re.findall(r'<tr>([\s\S]*?)</tr>', re.search(r'<tbody>([\s\S]*?)</tbody>', blk).group(1))]
            rows = [[b.text_of(c_) for c_ in r_] for r_ in raws]
            if len(rows) != len(y['legs']): fail(L, y['name'], 'rows', len(rows), len(y['legs']))
            per = set()
            for g, r, raw in zip(y['legs'], rows, raws):
                if g['untimed']:
                    if r[1] != '0': fail(L, y['name'], g['fr'], 'untimed leg typed', r[1]); continue
                    continue
                P = y['every']; vals = sorted(g['set']); Q = P; ss = {v % P for v in vals}
                for p in range(1, P):
                    if P % p == 0 and len(ss) >= 2 and {(v + p) % P for v in ss} == ss: Q = p; vals = sorted({v % p for v in vals}); break
                typed = (r[1], r[2].split(' ')[0] if r[2] else '', r[3])
                exp_off = str(vals[0]); exp_also = [str(v) for v in vals[1:]]
                if r[1] != str(Q) or not r[2].startswith(exp_off) or re.findall(r'<span class="sv">(\d+)</span>', raw[3]) != exp_also:
                    fail(L, y['name'], g['fr'], 'typed', typed, 'expected', Q, exp_off, exp_also)
                # the typed value is the real departure minus 61 (loop): check against the leg's real slots
                if sorted(g['set']) != sorted({(rr - 61) % P for rr in g['real']}): fail(L, y['name'], g['fr'], 'offset', g['set'], 'real', g['real'])
                per.add(len(g['real']) * (1440 // P))
                nrows += 1
            if len(per) > 1: fail(L, y['name'], 'ends at different rates', per)
            li = [b.text_of(z) for z in re.findall(r'<li>([\s\S]*?)</li>', re.search(r'<div class="stops">[\s\S]*?</div>', blk).group(0))]
            li = [re.sub(r' \((everyone gets off|numbered .*)\)$', '', z) for z in li]
            exp = []
            for i, g in enumerate(y['legs']):
                nx = y['legs'][(i + 1) % len(y['legs'])]; seq = g['stops'] if nx['stops'][0] != g['stops'][-1] else g['stops'][:-1]
                exp += seq
            if li != exp: fail(L, y['name'], 'stop list', len(li), len(exp), [p for p in zip(li, exp) if p[0] != p[1]][:3])
            if len(li) >= 256: fail(L, y['name'], len(li), 'stops: 256 or more')
            nstops += len(li)
    claims = open(os.path.join(PIPE, 'kladensko', 'audit-claims.txt'), encoding='utf-8').read()
    if not re.search(r'1\. Trips within 3 min of slots of two legs: 0', claims): fail('a real trip is typed twice (audit-claims.txt)')
    # two typed departures for one bus (claims rule 1b): each pair declared in config.json doubles and said on both cards (17 Dec 2026, review)
    m = re.search(r'1b\. Two typed departures for one bus \(12:30-18:30\): (\d+), not declared in config.json doubles: (\d+)', claims)
    if not m: fail('claims rule 1b missing')
    elif m.group(2) != '0': fail('two typed departures for one bus, not declared:', m.group(2))
    CFK = json.load(open(os.path.join(PIPE, 'kladensko', 'config.json'), encoding='utf-8'))
    for d in CFK.get('doubles', []):
        for nm_ in (d['a'], d['b']):
            L = next(L for L, x in S.items() if any(y['name'] == nm_ for y in x['sim'])); other = d['b'] if nm_ == d['a'] else d['a']
            t = b.text_of(C['l-' + L][1])
            if other not in t or 'same road' not in t: fail('double not said on the card', L, nm_, other)
    ndbl = int(m.group(1)) if m else 0
    if 'total 0' not in open(os.path.join(PIPE, 'kladensko', 'audit-path.txt'), encoding='utf-8').read(): fail('path audit')
    GH = json.load(open(os.path.join(PIPE, 'kladensko', 'data', 'derived', 'ghosts.json'), encoding='utf-8'))
    i0 = page.index('<h2 id="checks"'); chk = b.text_of(page[i0:page.index('<h3 class="okres" style="margin:14px 0 4px">Regional buses', i0)])
    items = {b.text_of(li) for li in re.findall(r'<li>([\s\S]*?)</li>', page[i0:page.index('<h3 class="okres" style="margin:14px 0 4px">Regional buses', i0)])}
    for z in GH:
        if not any(it.startswith(f"{z['name']} from {z['fr']}:") and z['clock'] in it for it in items): fail('typed departure with no real bus not on To check:', z['name'], z['fr'], z['clock'])
    ghosts = [z for z in GH if z['inwin']]
    # ------------------------------------------------------------------ the coach
    CO = json.load(open(os.path.join(HERE, 'data', 'kladensko_coaches.json'), encoding='utf-8'))
    for lic, x in CO.items():
        tag, a = C['c-' + lic[-3:]]
        rows = [[b.text_of(c_) for c_ in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)] for tr in re.findall(r'<tr>([\s\S]*?)</tr>', re.search(r'<tbody>([\s\S]*?)</tbody>', a).group(1))]
        for r, ty, deps in zip(rows, x['typed'], x['deps']):
            if r[1] != '480' or int(r[2].split(' ')[0]) != ty[0] or any((d - 61) % 480 != v for d, v in zip(sorted(deps), sorted(ty))): fail('coach', lic, r[:3], ty, deps)
        if int(b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', a).group(1))) != x['need']: fail('coach need', lic)
        if a.count('<div class="num">to come</div>') != x['need']: fail('coach places', lic)
        nrows += len(rows)
    print(f'  town and coach cards: {nrows} typed rows, {nstops} stops checked; ghost slots in the window on To check: {len(ghosts)}; '
          f'two typed departures for one bus: {ndbl}, all declared and said on both cards')
print('FAILED' if bad else 'all good', bad)

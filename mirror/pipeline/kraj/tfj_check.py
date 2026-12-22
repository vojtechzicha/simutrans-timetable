"""The Frýdek-Místek, Třinec and Frýdecko · Těšínsko pages against the timetable of 15 Dec 2026.   python3 -X utf8 kraj/tfj_check.py [--md file --before schedule.json]
fit() matches every real trip that leaves 12:00-20:00 with the typed slots (a slot stands for one trip that runs its direction and road, up to 10 min
away; a trip may ride over two lines, as 302 to Letná and on to Tesco) and is read by tfj_pages.py for the "To check" tables. The checks: typed departures per line and direction are
at least the real ones; every-480 lines have at most 4 rows (6 where the number changes without a transfer); every trip is matched or named on its
page; the values and stop lists on the pages are the ones of the state, the buses the ones of registers/MSK, each on one line."""
import collections, json, os, re, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); ST = os.path.join(PIPE, 'odis-regional-tfj', 'states', '2026-12-15')
ld = lambda *p: json.load(open(os.path.join(*p), encoding='utf-8'))
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
A, B = 720, 1200
PAGES = {'frydek-mistek': 'Frýdek-Místek.html', 'trinec': 'Třinec.html', 'frydecko-tesinsko': 'Frýdecko · Těšínsko.html'}
def stopname(z):
    """a stop as the pages of the kraj spell it"""
    return re.sub(r'náměstí(?=[A-ZÁ-Ž])', 'náměstí ', z).replace('T.G.Masaryka', 'T. G. Masaryka').replace('Mor.Ostrava', 'Moravská Ostrava').replace('Řepiště, U kříže', 'Řepiště, u kříže')
def lib_():
    sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ST
    a, sys.argv = sys.argv, sys.argv[:1]
    import lib
    sys.argv = a; return lib
def dd(st, tm):
    """the two stands of a bus station are one stop"""
    o, q = [], []
    for z, m in zip(st, tm):
        if o and o[-1] == z: continue
        o.append(z); q.append(m)
    return o, q
def two(st):
    """the stops with two stands in a row: their minute may be either stand's, so the next stop is compared"""
    return {a for a, b in zip(st, st[1:]) if a == b}
def fit():
    lib = lib_(); S = ld(ST, 'data', 'derived', 'schedule.json'); T = ld(ST, 'data', 'derived', 'trips.json'); STOPS = ld(HERE, 'data', 'tfj_stops.json')
    c = {}; al = lambda x: c.setdefault(x, lib.AL(lib.nm(x)))
    TR = []
    for L, tr in T.items():
        for t in tr:
            st, tm = dd([al(x) for x in t['stops']], t['times']); TR.append(dict(L=L, sp=t['sp'], lic=t['lic'], st=st, tm=tm, two=two([al(x) for x in t['stops']])))
    pair = collections.defaultdict(list)
    for t in TR:
        for i in range(len(t['st']) - 1): pair[(t['st'][i], t['st'][i + 1])].append(t['tm'][i + 1] - t['tm'][i])
    legs = []
    for L, x in S.items():
        if L.startswith('_'): continue
        rows = [g for g in STOPS['l' + ('' if L in ('383', '387') else '-') + L] if not g.get('gap')]; k = 0
        for s in x['sim']:
            for g in s['legs']:
                r = rows[k]; k += 1; assert r['sim'] == s['name'], (L, s['name'], r['sim'])
                if g['untimed']: continue
                st, _ = dd([lib.AL(z) for z in r['stops']], r['stops'])
                off = [0]
                for a, b in zip(st, st[1:]): off.append(off[-1] + (statistics.median(pair[(a, b)]) if (a, b) in pair else 2))
                nums = {q for l in g['lines'] for q in l.split('+')}
                same = [t for t in TR if t['L'] in nums and any(t['st'][i:i + len(st)] == st for i in range(len(t['st'])))]
                if same:             # a trip that runs the whole row: its own minutes, the one nearest a slot
                    def key(t):
                        i = next(i for i in range(len(t['st'])) if t['st'][i:i + len(st)] == st); d = t['tm'][i]
                        return min(min((d - q) % s['every'], (q - d) % s['every']) for q in g['real']), not 660 <= d < 1260, i, d
                    t = min(same, key=lambda t: key(t)[:2]); i = key(t)[2]; off = [m - t['tm'][i] for m in t['tm'][i:i + len(st)]]
                elif off[-1]: off = [round(o * g['rt'] / off[-1]) for o in off]
                legs.append(dict(H=L, sim=s['name'], every=s['every'], g=g, two=two([lib.AL(z) for z in r['stops']]), st=st, off=off, nums=nums, joined=any('+' in l for l in g['lines']),
                                 slots=[m for m in range(640, 1280) if m % s['every'] in {q % s['every'] for q in g['real']}]))
    day = [t for t in TR if A <= t['tm'][0] < B]
    pairs = []
    for n, t in enumerate(day):
        for m, l in enumerate(legs):
            if t['L'] not in l['nums']: continue
            best = []
            for i0 in range(len(t['st'])):
                for j0 in [k for k, z in enumerate(l['st']) if z == t['st'][i0]]:
                    p, j = [(i0, j0)], j0
                    for i in range(i0 + 1, len(t['st'])):
                        k = next((k for k in range(j + 1, min(len(l['st']), j + 24)) if l['st'][k] == t['st'][i]), None)
                        if k is not None: p.append((i, k)); j = k
                    if len(p) > len(best): best = p
                if len(best) >= len(t['st']) - i0: break
            if len(best) < 2: continue
            cov = len(best) / len(t['st']); n1, n2 = best[-1][0] - best[0][0] + 1, best[-1][1] - best[0][1] + 1
            # its direction and road: a real part of the trip or of the row, and most stops between its ends on both (a trip the other way, or one that branches off, shares only a few)
            if max(cov, len(best) / len(l['st'])) <= .5 or cov < .8 and len(best) / max(n1, n2) < .5: continue
            if cov <= .5 and best[-1][1] < len(l['st']) - 1 and best[-1][0] < len(t['st']) - 1: continue
            c = best[1] if t['st'][best[0][0]] in t['two'] | l['two'] else best[0]
            for q in l['slots']:
                d = t['tm'][c[0]] - l['off'][c[1]] - q
                if abs(d) <= 10: pairs.append(((cov < .8) * 2 + (abs(d) > 3), -round(cov, 1), abs(d), n, m, q, d, best))
    pairs.sort(key=lambda x: x[:6]); used = {}; got = collections.defaultdict(list)
    for *_, n, m, q, d, p in pairs:
        ky = (m, q, day[n]['L'], p[0][1] // 4) if legs[m]['joined'] else (m, q)
        if ky in used: continue
        have = {i for _, _, _, pp in got[n] for i in range(pp[0][0], pp[-1][0] + 1)}; rng = set(range(p[0][0], p[-1][0] + 1))
        if len(rng - have) < 2 or len(rng & have) > 1: continue
        used[ky] = n; got[n].append((m, q, d, p))
    trips = []
    for n, t in enumerate(day):
        g = sorted(got[n], key=lambda x: x[3][0][0]); idx = {i for _, _, _, p in g for i, _ in p}; cov = len(idx) / len(t['st'])
        first, last = (min(idx), max(idx)) if idx else (0, 0)
        loop = t['st'][0] == t['st'][-1]
        # or a short row (302 Tesco, 301 Řepiště) takes one end of the trip whole
        part = any(len(p) >= .9 * len(legs[m]['st']) and (p[0][0] == 0 or p[-1][0] == len(t['st']) - 1) for m, _, _, p in g)
        trips.append(dict(t, served=cov >= .4 or part, dev=max((abs(d) for _, _, d, _ in g), default=None), on=[(legs[m]['sim'], q) for m, q, _, _ in g],
                          late_start=t['st'][first] if g and first > 1 and not loop else None, early_end=t['st'][last] if g and last < len(t['st']) - 2 and not loop else None))
    ok = {(k[0], k[1]) for k in used}
    ghosts = [dict(H=l['H'], sim=l['sim'], every=l['every'], fr=l['g']['fr'], to=l['g']['to'], at=[q for q in l['slots'] if A <= q < B and (m, q) not in ok]) for m, l in enumerate(legs)]
    # typed departures per line number and direction (odd / even trip numbers): a row counts for the direction most of its trips have
    typed = collections.Counter(); real = collections.Counter((t['L'], t['sp'] % 2) for t in day)
    def rides(t, st):
        """the trip's stops in order on the row's road"""
        best = 0
        for j0 in [k for k, z in enumerate(st) if z in t['st'][:3]]:
            n, j, i = 1, j0, t['st'].index(st[j0])
            for z in t['st'][i + 1:]:
                k = next((k for k in range(j + 1, min(len(st), j + 24)) if st[k] == z), None)
                if k is not None: n += 1; j = k
            best = max(best, n)
        return best / len(t['st'])
    for m, l in enumerate(legs):
        n_ = sum(A <= q < B for q in l['slots'])
        for L in l['nums']:
            v = {t['sp'] % 2 for t in TR if t['L'] == L and 600 <= t['tm'][0] < 1260 and rides(t, l['st']) >= .75}
            for d in v: typed[(L, d)] += n_
    return dict(S=S, T=T, legs=legs, trips=trips, ghosts=ghosts, typed=typed, real=real, all=TR)
def pages_ok(F):
    """the cards on the three pages: typed values, counts, stop lists and buses against the state"""
    sys.path.insert(0, HERE)
    import build as b, tfj_buses
    bad = 0; n = rows = lists = 0; src = collections.Counter(); used = collections.Counter(); plain = lambda z: re.sub(r'\W', '', html_un(z))
    for name, out in PAGES.items():
        h = open(os.path.join(b.ROOT, out), encoding='utf-8').read(); sp = ld(HERE, 'sheets', name + '.json')
        for g in sp['groups']:
            for c in g['cards']:
                if not c[0].startswith('%'): continue
                n += 1; L = re.search(r'\d+', c[1]).group(0); art = re.search(rf'<article\b[^>]*\bid="{re.escape(c[1])}"[\s\S]*?</article>', h).group(0); x = F['S'][L]
                parts = re.split(r'(?=<div class="sched">)', art)[1:]
                if len(parts) != len(x['sim']): print('  FAIL', c[1], 'Simutrans lines', len(parts), len(x['sim'])); bad += 1; continue
                for s, q in zip(x['sim'], parts):
                    exp = [(s['every'], sorted(z['set'])) if not z['untimed'] else (0, []) for z in s['legs']]
                    got = [(int(b.text_of(td[1])), sorted(int(v) for v in re.findall(r'<span class="sv">(\d+)</span>', td[2] + td[3]))) for tr in re.findall(r'<tr>([\s\S]*?)</tr>', q.split('<tbody>')[1].split('</tbody>')[0]) for td in [re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)]]
                    rows += len(exp)
                    if exp != got: print('  FAIL', c[1], s['name'], 'values', exp, got); bad += 1
                    nums = [html_un(v) for v in re.findall(r'<li class="v[^>]*><span class="num veh" data-v="([^"]+)"', q)]; want = [v['num'] or v['plate'] for v in tfj_buses.of(s['name'], s['need'])]
                    if nums != want: print('  FAIL', c[1], s['name'], 'buses', nums, want); bad += 1
                    for v in tfj_buses.of(s['name'], s['need']): src[v['src']] += 1; used[v['plate'] or v['num']] += 1
                    k = int(re.search(r'in order \((\d+)\)', q).group(1)); k2 = len(re.findall(r'<li>', q.split('<ol>')[1].split('</ol>')[0]))
                    if k != k2 or k >= 256: print('  FAIL', c[1], s['name'], 'stops', k, k2); bad += 1
                    # every row's own stops, first to last, one after the other in the printed list (which closes on stop 1)
                    pl = [plain(b.text_of(re.sub(r'<small>[\s\S]*?</small>', '', z))) for z in re.findall(r'<li>([\s\S]*?)</li>', q.split('<ol>')[1].split('</ol>')[0])]; ring = pl * 2
                    for g in [g for g in ld(HERE, 'data', 'tfj_stops.json')[c[1]] if g['sim'] == s['name'] and not g['untimed']]:
                        w = [plain(stopname(z)) for z in g['stops']]; lists += 1
                        if not any(ring[i:i + len(w)] == w for i in range(len(pl))): print('  FAIL', c[1], s['name'], 'stop list misses the row', w[0], '->', w[-1]); bad += 1
                    m = [v for _, vs in exp for v in vs]
                    if len(set(m)) and any(not 0 <= v < s['every'] for v in m) or 1440 % s['every']: print('  FAIL', c[1], s['name'], 'range'); bad += 1
        ids = set(re.findall(r'\bid="([^"]+)"', h))
        for a in set(re.findall(r'href="#([^"+]+)"', h)):
            if html_un(a) not in {html_un(i) for i in ids}: print('  FAIL', out, 'link to nothing', a); bad += 1
    for v, k in used.items():
        if k > 1: print('  FAIL bus on two lines', v); bad += 1
    print(n, 'cards', rows, 'rows checked,', lists, 'stop lists against tfj_stops.json, buses', dict(src), 'FAILED ' + str(bad) if bad else 'all good')
    return bad
def html_un(x):
    import html
    return html.unescape(x)
def table(F, before):
    """the method check's table: every public line, before and now"""
    O = ld(before) if before else {}; out = ['| Line | 12 Dec (every × rows, buses) | Now (name, every, rows × slots, buses) | Real each way 12–20 | Typed each way | No slot within 10 min |', '|---|---|---|---|---|---|']
    f = lambda s: f"{s['name']}: {s['every']}, {'+'.join(str(len(g['real'])) if not g['untimed'] else '0' for g in s['legs'])}, {s['need']}"
    host = collections.defaultdict(set)
    for l in F['legs']:
        for q in l['nums']: host[q].add(l['H'])
    for L in sorted({l for l in F['S'] if not l.startswith('_')} | {l for l in host} | {l for l in O if not l.startswith('_') and l not in ('365', '371', '662')}, key=lambda l: int(re.sub(r'\D', '', l))):
        o = '; '.join(f(s) for s in O.get(L, {}).get('sim', [])) or '–'
        n = '; '.join(f(s) for s in F['S'].get(L, {}).get('sim', [])) or ('on ' + ', '.join(sorted(host[L])) if L in host else 'left out')
        r = [F['real'].get((L, d), 0) for d in (1, 0)]; t = [F['typed'].get((L, d), 0) for d in (1, 0)]; no = sum(not t_['served'] for t_ in F['trips'] if t_['L'] == L)
        b1 = sum(s['need'] for s in O.get(L, {}).get('sim', [])); b2 = sum(s['need'] for s in F['S'].get(L, {}).get('sim', []))
        out.append(f'| {L} | {o}{" = " + str(b1) if b1 else ""} | {n}{" = " + str(b2) if b2 else ""} | {r[0]} / {r[1]} | {t[0]} / {t[1]} | {no or "–"} |')
    return '\n'.join(out)
if __name__ == '__main__':
    F = fit(); bad = 0; thin = []
    for k in sorted(F['real']):
        if F['real'][k] > F['typed'].get(k, 0) and any(k[0] in l['nums'] for l in F['legs']): thin.append((k[0], 'odd' if k[1] else 'even', F['real'][k], F['typed'].get(k, 0)))
    print('fewer typed than real (line, direction, real, typed):', *thin, sep='\n   ')
    for L, x in F['S'].items():
        if L.startswith('_'): continue
        for s in x['sim']:
            n = len({q for g in s['legs'] for l in g['lines'] for q in l.split('+')})
            if s['every'] == 480 and len(s['legs']) > (6 if n > 1 else 4): print('ROWS', L, s['name'], len(s['legs'])); bad += 1
            for g in s['legs']:
                if len(g.get('real') or []) > 4: print('more than 4 slots', s['name'], g['fr'], len(g['real']))
    un = [t for t in F['trips'] if not t['served'] and any(t['L'] in l['nums'] for l in F['legs'])]
    bad += pages_ok(F)
    if '--md' in sys.argv: open(sys.argv[sys.argv.index('--md') + 1], 'w', encoding='utf-8').write(table(F, sys.argv[sys.argv.index('--before') + 1] if '--before' in sys.argv else None) + '\n')
    print('real trips 12:00-20:00:', len([t for t in F['trips'] if any(t['L'] in l['nums'] for l in F['legs'])]), '| no slot within 10 min:', len(un))

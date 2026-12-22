"""Steps a state adds to the pipeline (run_state.py of the trams and of ../ostrava-trolleybus): they work on the state's own derived files and page,
so config.json alone still rebuilds the published sheets.

resize          after 04b_rebase: the need of a line again, from the running times of the trips its rows really fit (04_roster averages 15:00-18:00, so
                line 3's faster trips after 17:00 hid its 1-min turn) and with no turn below min_turn minutes
game_roster     after 04b_rebase: the vehicles of a Simutrans line set by number, a surplus tram dropped, the "not needed" lists of the named lines
                recomputed (the other cards are built and keep their text)
entry_kind      after 06_render: a timed entry that is not a loop entry in the game ("T stop", "Only load entry") takes the real minute, in
                schedule.json (set, kind) and on the page"""
import collections, html, json, os, re

def resize(lib, spec):
    R = lib.load('roster.json'); S = lib.load('schedule.json'); T = lib.load('trips.json'); nm = lib.make_nm(lib.CONFIG); C = lib.CONFIG
    for L in spec['lines']:
        for b in R['branches'][L]:
            row = lambda x, y: next(p for p in S[L] if p.get('every') and p['fr'] == x and p['to'] == y)
            pa, pb = row(b['a'], b['b']), row(b['b'], b['a']); rts = []
            for p in (pa, pb):
                r = [t['arr'] - t['dep'] for t in T[L] if nm(t['fr']) == p['fr'] and nm(t['to']) == p['to'] and p['first'] <= t['dep'] <= p['last'] and t['dep'] % p['every'] in p['real']]
                rts.append(collections.Counter(r).most_common(1)[0][0])
            lays = [max(min(C['cycle_lay'], b['lay_' + k]), spec['min_turn']) for k in 'ab']
            n, cyc, w = lib.pattern_need([pa, pb], rts, lays, C['cycle_t0'])
            print('resize', L, b['a'], '-', b['b'], b['need'], '->', n, 'round', cyc, 'running', rts, 'waits', w)
            b.update(need=n, cycle=cyc, waits=w, runtimes=rts, lay_a=lays[0], lay_b=lays[1])
    lib.save('roster.json', R)

def game_roster(lib, spec):
    R = lib.load('roster.json'); fleet = {int(k): v for k, v in lib.load('fleet.json').items()}; C = lib.CONFIG
    for L, br in spec.items():
        if L.startswith('_') or not isinstance(br, dict) or L == 'drop_surplus': continue
        for bi, nums in br.items():
            bi = int(bi); have = {u[1][0]: u for u in R['roster'][L] if u[3] == bi}
            new = [have.get(int(n)) or [fleet[int(n)]['cat'], [int(n)], '', bi] for n in nums]
            R['roster'][L] = [u for u in R['roster'][L] if u[3] != bi] + new
            b = R['branches'][L][bi]; b['assigned'] = len(new)
            assert b['need'] == len(new), (L, bi, 'needs', b['need'], 'has', len(new))
    for L, out in spec.get('drop_surplus', {}).items(): R['surplus'][L] = [u for u in R['surplus'].get(L, []) if not set(u[1]) & set(out)]
    # the "not needed" lists, as 04b_rebase makes them
    counted = {n for us in R['roster'].values() for u in us for n in u[1]}; live = {int(k) for k in lib.load('live.json')['cars']}
    aff = collections.defaultdict(collections.Counter); last = {}
    for l, t, nums, w, k, no in lib.load('records.json')['records']:
        for n in nums: aff[n][l] += w
    for l, rows in json.load(open(os.path.join(lib.RAW, 'history.json'), encoding='utf-8')).items():
        for r in rows:
            d = lib.record_date(r['date'])
            for n in [int(x) for x in re.findall(r'\d{3,4}', r['car'])] if d else []: last[(n, l)] = max(last.get((n, l), ''), d.isoformat())
    ok = lambda n: n in fleet and (n in live or fleet[n]['state'] == 'zar') and fleet[n]['cat'] not in ('?',) + tuple(C['types_not_planned'])
    for L in spec.get('spares_of', []):
        sur = {n for u in R['surplus'].get(L, []) for n in u[1]}
        R['spares'][L] = [dict(car=n, last=last.get((n, L), ''), weight=round(aff[n][L], 1))
                          for n in sorted((n for n in aff if aff[n][L] and ok(n) and n not in counted and n not in sur), key=lambda n: last.get((n, L), ''), reverse=True)]
    lib.save('roster.json', R)

def entry_kind(lib, spec):
    S = lib.load('schedule.json'); p = os.path.join(lib.PROJECT, lib.CONFIG['output_html']); h = open(p, encoding='utf-8').read(); E = html.escape
    for L, rows in spec.items():
        if L.startswith('_'): continue
        for k, kind in rows.items():
            fr, to = k.split(' > '); (r,) = [x for x in S[L] if x['fr'] == fr and x['to'] == to and x.get('every')]
            (v,), (real,) = r['set'], r['real']; i = h.index(f'<article class="card" id="l{L}">'); z = h.index('</article>', i); a = h[i:z]
            old = (f"{E(fr)} &rarr; {E(to)}<span class='lp'>loop · 1 min early</span></td><td class='n sv'>{r['every']}</td><td class='n sv'>{v}<small class='real'>")
            assert a.count(old) == 1, (L, k)
            a = a.replace(old, old.replace('loop · 1 min early', f'{kind} · real minute').replace(f"<td class='n sv'>{v}<small", f"<td class='n sv'>{real}<small"))
            h = h[:i] + a + h[z:]; r['set'] = [real]; r['kind'] = kind
    open(p, 'w', encoding='utf-8').write(h); lib.save('schedule.json', S)

"""The stops of every Olomouc line as it is modelled -> data/olomouc_stops.json {card id: [{line, fr, to, stops, n, of, times, other}]}
The route variant of a row is the one its own typed minutes belong to: the trips that leave at the row's minutes (afternoon 14:00-18:00)
vote, the trip nearest 16:00 breaks a tie. Every other variant of the row is kept in `other` with its times, for the card."""
import collections, importlib.util, json, os, re
import build as b, stops as st
D = '2026-12-15'; Z = os.path.join(b.PIPE, 'olomouc', 'data', 'raw', 'gtfs', '2026-12-11', 'gtfs.zip')
R = st.load(Z, D, {str(i) for i in range(1, 60)})
S = json.load(open(os.path.join(b.PIPE, 'olomouc-bus', 'states', D + '.json'), encoding='utf-8'))
T = json.load(open(os.path.join(b.PIPE, 'olomouc-bus', 'data', 'derived', D, 'timetable.json'), encoding='utf-8'))
# lines of another operator (61): from the CIS JR export the bus pipeline names in its state
_sp = importlib.util.spec_from_file_location('olobus_common', os.path.join(b.PIPE, 'olomouc-bus', 'scripts', 'common.py')); obc = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(obc)
for l_, cfg in S.get('jdf_lines', {}).items(): R[l_] = [list(zip(t['stops'], t['times'])) for t in obc.jdf_trips(cfg, l_, D.replace('-', ''))]
AL = {'Neředín, krematorium': 'Neředín,kremat.'}
FULL = [(r'^Nám\.\s*', 'Náměstí '), (r'\bnám\.', 'náměstí'), (r'Aut\.\s*nádr(aží|\.)', 'Autobusové nádraží'), (r'kremat\.', 'krematorium'), (r',(?=\S)', ', '), (r'nádr\.', 'nádraží'), (r'bazil\.', 'bazilika')]
def full(x):
    for a, c in FULL: x = re.sub(a, c, x)
    return x
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
out = {}; bad = []
# a stop no other line serves, on some trips of this row: the row takes the variant that stops there (no extra bus)
PREFER = {('line-28', 'Technologický park'): 'Kafkova', ('line-11R+Z', 'Svatý Kopeček, ZOO'): 'Droždín, dol. konec', ('line-15', 'Bukovany'): 'Bystrovany, Lidl sklad', ('line-13', 'Šlechtitelů'): 'Zora',
          ('line-20', 'Chomoutov, škola'): 'Horka, areál Delta', ('line-25', 'Nový Dvůr'): 'Olma', ('line-61', 'Tržnice, plocha'): 'Aut.nádraží podchod', ('line-61', 'Velký Týnec, Vsisko, Olympia'): 'Aut.nádraží podchod'}
def row(cid, line, fr, to, every, real, merged=(), sim=None):
    """real = the row's real minutes (mod every, from midnight)"""
    na = st.norm(AL.get(fr, fr)); al = S['alias'].get(line, {})
    ends = {st.norm(AL.get(to, to))} | {st.norm(k) for k, v in al.items() if v == to}
    starts = [na] + [st.norm(k) for k, v in al.items() if v == fr]
    P = []; start = {}      # start: does the trip begin at this stop, or pass it from another end
    for t in R[line]:
        ns = [st.norm(x) for x, _ in t]
        i = ns.index(na) if na in ns else (ns.index(starts[1]) if len(starts) > 1 and starts[1] in ns else None)
        if i is None: continue
        j = [k for k in range(i + 1, len(ns)) if ns[k] == st.norm(AL.get(to, to))] or [k for k in range(i + 1, len(ns)) if ns[k] in ends]
        if j: P.append((tuple(x for x, _ in t[i:(j[-1] if fr == to else j[0]) + 1]), t[i][1])); start[P[-1]] = i == 0
    if cid == 'line-27':   # out and straight back: the two halves are two trips in the feed
        P = []
        for t in R['27']:
            if t[0][0] == 'Tržnice':
                w = next((u for u in R['27'] if u[0][0] == t[-1][0] and abs(u[0][1] - t[-1][1]) <= 2), None)
                if w: P.append((tuple(x for x, _ in t) + tuple(x for x, _ in w[1:]), t[0][1]))
        to = 'Tržnice'
    if not P: bad.append((cid, line, fr, to)); return
    allP = P
    pf = PREFER.get((cid, fr)); Q = [x for x in P if pf in x[0]] if pf else P
    W = [(s, m) for s, m in Q if 840 <= m < 1080] or [(s, m) for s, m in Q if 780 <= m < 1140] or Q
    hit = [(s, m) for s, m in W if any((m - r) % every in (0, 1, every - 1) for r in real)] or W
    c = collections.Counter(s for s, _ in hit); top = max(c.values())
    best = min((x for x in hit if c[x[0]] == top), key=lambda x: abs(x[1] - 975))[0]
    other = collections.defaultdict(list)
    for s, m in allP:
        if s != best and 780 <= m < 1140 and start.get((s, m), True): other[s].append(hm(m))
    ch = [hm(m) for s, m in sorted(allP, key=lambda x: x[1]) if s == best and 780 <= m < 1140]
    out.setdefault(cid, []).append(dict(sim=sim or line, line=line, fr=fr, to=to, stops=[full(x) for x in best], times=ch,
        other=[dict(times=sorted(v, key=lambda x: int(x.split(':')[0]) * 60 + int(x[-2:])), without=[full(x) for x in best if x not in s], also=[full(x) for x in s if x not in best]) for s, v in other.items()]))
for x in b.IDX['olomouc-tram-peak-fleet']['lines']:
    cid = x['id']; h = b.src('olomouc-tram-peak-fleet').article(cid); lb = b.text_of(b.inner('span', h, 'lb'))
    t = b.rows_of(re.search(r'<table class="st">[\s\S]*?</table>', h).group(0)); ix = {b.text_of(y): i for i, y in enumerate(t[0])}
    for r in t[1:]:
        e = re.sub(r'<span class="lp[^"]*">[\s\S]*?</span>', '', r[ix['Terminus entry']]); a, d = [y.strip() for y in b.text_of(e).split('→')]
        ev = int(b.text_of(r[ix['Departure every']])); loop = 'loop · 1 min' in b.text_of(r[ix['Terminus entry']])
        offs = [int(re.match(r'\d+', b.text_of(r[ix['Offset']])).group(0))] + [int(y) for y in re.findall(r'\d+', re.sub(r'<small[\s\S]*?</small>', '', r[ix['Also at']]))]
        sm = [x for x in re.findall(r'<span class="lp st">([\s\S]*?)</span>', r[ix['Terminus entry']]) if not x.startswith('no loop')]
        row(cid, b.text_of(r[ix['Line']]) if 'Line' in ix else lb, a, d, ev, [(o + 60 + loop) % ev for o in offs], sim=sm[0] if sm else None)
for s in T['schedule']:
    if s['id'] == '31':   # one bus, two ends in turn: the four real trips 14:34, 14:41, 14:56, 15:09
        for fr, to, at in (('Hlavní nádraží', 'Sigma', 874), ('Sigma', 'Hlavní nádraží', 881), ('Hlavní nádraží', 'Týneček', 896), ('Týneček', 'Hlavní nádraží', 909)):
            t = next(t for t in R['31'] if t[0] == (fr, at) and t[-1][0] == to)
            out.setdefault('line-31', []).append(dict(line='31', untimed=fr != 'Hlavní nádraží', fr=fr, to=to, stops=[full(x) for x, _ in t], times=[hm(at)], other=[]))
        continue
    for r in s['rows']: row('line-' + s['id'], r['line'], r['stop'], r['to'], r['every'], r['real'], r['merged'])
# 25 from Nový Dvůr to Hlavní nádraží only: the row's other trips, with their road
x = out['line-25'][1]
for t in R['25']:
    if t[0][0] == 'Nový Dvůr' and t[-1][0] == 'Hlavní nádraží' and 780 <= t[0][1] < 1140:
        ns = [n for n, _ in t]; mine = x['stops']; x['other'].append(dict(times=[hm(t[0][1])], without=[y for y in mine if y not in map(full, ns)], also=[full(y) for y in ns if full(y) not in mine]))
x['other'].sort(key=lambda o: int(o['times'][0].split(':')[0]) * 60 + int(o['times'][0][-2:]))
# 28 back: the route of 13:36 (Kafkova and Centrum Haná are on no other line), ending where the peak trips end
x = out['line-28'][1]; x['stops'][-1] = 'Tržnice, plocha'; x['other'] = [dict(times=['14:40', '15:47', '16:32'], without=['Kafkova', 'Centrum Haná'], also=[])]
for k, v in out.items():
    for x in v: print(k, x['line'], x['fr'], '->', x['to'], len(x['stops']), 'stops; leaves', ' '.join(x['times'][:8]), '| other:', [(o['times'], '-', o['without'], '+', o['also']) for o in x['other']])
print('NOT FOUND', bad)
# the legs of a line must join up: each ends at the stop the next one starts from
for k, v in out.items():
    for g in v:
        if not (st.norm(g['stops'][0]) == st.norm(g['fr']) and st.norm(g['stops'][-1]) == st.norm(g['to'])): print('ENDS DO NOT MATCH', k, g['fr'], '->', g['to'], '| list runs', g['stops'][0], '->', g['stops'][-1])
# coverage: every stop any city line serves on the afternoon of the day is on one modelled line
srv = collections.defaultdict(set)
for L, ts in R.items():
    for t in ts:
        for n, m in t:
            if 780 <= m < 1140: srv[full(n)].add(L)
on = {x for v in out.values() for g in v for x in g['stops']}
print('stops served 13-19:', len(srv), '| on a modelled line:', len(set(srv) & on))
print('NOT on any modelled line:', sorted((n, sorted(L, key=int)) for n, L in srv.items() if n not in on))
json.dump(out, open(os.path.join(b.HERE, 'data', 'olomouc_stops.json'), 'w', encoding='utf-8'), ensure_ascii=False)

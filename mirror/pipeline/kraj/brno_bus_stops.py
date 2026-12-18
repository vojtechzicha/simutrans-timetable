"""The stops of every Simutrans line of "Brno: buses", in the order to build them -> data/brno-bus_stops.json
{card id: [{sim, legs: [{line, fr, to, stops, times, other, untimed?, empty?}]}]}, plus the coverage check of the page.
   python3 -I kraj/brno_bus_stops.py      (after brno-bus/scripts/run.py --state 2026-12-15)

Trips: the brno-bus state's own timetable (brno-bus/data/raw/gtfs/jdf-2026-12-15/gtfs.zip, the CIS JŘ trips of 15 Dec, DPMB's of 10 Dec).
The route variant of a row is the one its own typed minutes belong to: the trips of the row's leg (line, from, to; a minute filter
where the state has one) that leave at the row's real minutes 14:00-18:00 vote, the trip nearest 16:15 breaks a tie. Every other
variant of the leg in 13:00-19:00 is kept in `other` with its times. An untimed far end with passengers (63 at Pod Hády) is a leg
like any other; an empty run (E50, E75, 77A) is a leg with no stops. Coverage: every stop the page's lines serve 13:00-19:00 is on
some Simutrans line's list, or named with the reason (data/brno-bus_cover.json)."""
import collections, csv, io, json, os, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
D = '2026-12-15'
S = json.load(open(os.path.join(PIPE, 'brno-bus', 'states', D + '.json'), encoding='utf-8'))
T = json.load(open(os.path.join(PIPE, 'brno-bus', 'data', 'derived', D, 'timetable.json'), encoding='utf-8'))
Z = zipfile.ZipFile(os.path.join(PIPE, 'brno-bus', 'data', 'raw', 'gtfs', S['gtfs_date'], 'gtfs.zip'))
rd = lambda n: list(csv.DictReader(io.TextIOWrapper(Z.open(n), encoding='utf-8')))
R = {r['route_id']: r['route_short_name'] for r in rd('routes.txt')}
TR = {r['trip_id']: r for r in rd('trips.txt')}
mins = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
ST = collections.defaultdict(list)
for r in rd('stop_times.txt'): ST[r['trip_id']].append((int(r['stop_sequence']), r['stop_id'], mins(r['departure_time'])))
TRIPS = collections.defaultdict(list)          # line -> [(stops, dep, trip id, licence)]
for k, v in ST.items():
    v.sort(); TRIPS[R[TR[k]['route_id']]].append((tuple(x[1] for x in v), v[0][2], k, TR[k]['licence']))

def leg(line, fr, to, every, real, filt=None, prefer=None):
    P = [(s, m) for s, m, k, lic in TRIPS[line] if s[0] == fr and s[-1] == to and (not filt or m % filt['mod'] in filt['keep'])]
    if not P: return None
    W = [(s, m) for s, m in P if 840 <= m < 1080] or P
    hit = [(s, m) for s, m in W if every and any((m - r) % every == 0 for r in real)] or W
    if prefer: hit = [x for x in hit if prefer(x)] or hit
    c = collections.Counter(s for s, _ in hit); top = max(c.values())
    best = min((x for x in hit if c[x[0]] == top), key=lambda x: abs(x[1] - 975))[0]
    other = collections.defaultdict(list)
    for s, m in P:
        if s != best and 780 <= m < 1140: other[s].append(m)
    return dict(line=line, fr=fr, to=to, stops=list(best), times=[hm(m) for s, m in sorted(P, key=lambda x: x[1]) if s == best and 780 <= m < 1140],
                other=[dict(times=[hm(m) for m in sorted(v)], without=[x for x in best if x not in s], also=[x for x in s if x not in best],
                            order=[x for x in s if x in best] != [x for x in best if x in s]) for s, v in other.items()])

# a row whose typed minutes run two variants equally: the one of the model hour (211: the round through Vojanka, 15:08 and 16:08)
PREFER = {('211', 'Bílovice nad Svitavou, Soběšická'): lambda x: 'Bílovice nad Svitavou, Vojanka' in x[0]}
out = {}; bad = []
SL = {x['id']: x for x in S['simutrans_lines']}
for s in T['schedule']:
    sl = SL[s['id']]; cid = sl.get('card') or 'line-' + s['id'].replace('+', '-'); legs = []
    E = list(sl['entries']); rows = [r for r in s['rows'] if not (r.get('untimed') and not r.get('passenger'))]
    for e, r in zip(E, rows):
        g = leg(e[0], e[1], e[2], r['every'], r['real'], e[3] if len(e) > 3 and isinstance(e[3], dict) and 'mod' in e[3] else None, PREFER.get((s['id'], e[1])))
        if not g: bad.append((cid, e[:3])); continue
        if r.get('untimed'): g['untimed'] = True
        legs.append(g)
    for st, (back, mn) in sl.get('empty_return', {}).items():
        legs.append(dict(line=s['id'], fr=st, to=back, stops=[], empty=True, minutes=mn))
    out[cid] = [dict(sim=s['id'], legs=legs)]
n_ = {cid: sum(max(0, len(g['stops']) - 1) for g in v[0]['legs']) + sum(1 for g in v[0]['legs'] if g.get('empty')) for cid, v in out.items()}
print('NOT FOUND', bad)
print('longest stop lists:', sorted(n_.items(), key=lambda x: -x[1])[:5])
assert max(n_.values()) < 256

# ---- coverage: every stop served 13:00-19:00 by a line of this page
PAGE = set(S['line_order']) | {'š85', 'š86', 'š88'}     # the plan's lines with afternoon trips that have no Simutrans line here
srv = collections.defaultdict(set)
for L in PAGE:
    for s, m, k, lic in TRIPS[L]:
        stt = ST[k]
        for q, n, t in stt:
            if 780 <= t < 1140: srv[n].add(L)
on = {x for v in out.values() for g in v[0]['legs'] for x in g['stops']}
miss = {n: sorted(L) for n, L in srv.items() if n not in on}
print('stops served 13-19:', len(srv), '| on a Simutrans line:', len(set(srv) & on), '| not:', len(miss))
for n, L in sorted(miss.items()): print('   ', n, L)
json.dump(out, open(os.path.join(HERE, 'data', 'brno-bus_stops.json'), 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(dict(served=len(srv), missing=miss), open(os.path.join(HERE, 'data', 'brno-bus_cover.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

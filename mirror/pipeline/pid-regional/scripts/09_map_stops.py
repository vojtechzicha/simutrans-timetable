"""Every PID bus/trolleybus line of the 13 Dec 2026 timetable with its stops, each matched to a halt of the save.

python3 -I scripts/09_map_stops.py <out.json>  (for the simutrans-map session: tools/corridor/pid-lines.json)
Timetable: pid-regional's PID GTFS of 3 Dec 2026 (feed 3-16 Dec); trips of services running on 13-16 Dec only (the old
timetable ends 12 Dec); trips_per_day on Tue 15 Dec 2026 (pid-regional's service day).
Save: the simutrans-map export czr.json (FORK-CZR-VZ-platforms, 3 Dec 2026 18:50 UTC) + halts of the road-line export of
4 Dec 08:24 (praha-bus/data/raw/game/2026-12-04-0824/lines.json).
Match: by name (praha-bus 03_compare rules: every ' / ' part, [tags], (..), <..> and 'Praha, ' dropped; abbreviations as
prefixes; town repeated), gated by position: a frame from unique exact-name pairs (local weighted affine, real km -> tiles)
must put the halt within GATE km of the real stop. No stop is called built on position alone; the nearest bus halt is
given as a hint.
"""
import csv, io, json, math, os, re, sys, unicodedata, zipfile, collections, bisect

W = os.path.expanduser('~/Documents/personal/transport fun/Simutrans-Timetable/pipeline')
GTFS = f'{W}/pid-regional/data/raw/gtfs/2026-12-03/gtfs.zip'
CZR = os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-map/tools/corridor/czr.json')
LINES_EXP = f'{W}/praha-bus/data/raw/game/2026-12-04-0824/lines.json'
DERIVED = f'{W}/pid-regional/data/derived/lines.json'
BUILT = os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-timetable/data/built.json')
OUT = sys.argv[1]
MODE = sys.argv[2] if len(sys.argv) > 2 else 'bus'   # bus = buses + trolleybuses; rail = trams + trains
RT = {'bus': ('3', '11'), 'rail': ('0', '2')}[MODE]
MOD = {'3': 'bus', '11': 'trolleybus', '0': 'tram', '2': 'rail'}
HT = {'bus': {'bus'}, 'trolleybus': {'bus'}, 'tram': {'tram'}, 'rail': {'rail'}}
DAYS = ['20261213', '20261214', '20261215', '20261216']; DAY = '20261215'
GATE = 3.0 if MODE == "bus" else 6.0   # km: a name match farther than this (frame estimate) is a different place (rail: sparser frame, unique station names)
NEAR = 0.6      # km: nearest-halt hint radius

def rd(z, name): return csv.DictReader(io.TextIOWrapper(z.open(name), encoding='utf-8-sig'))

# ------------------------------------------------------------------ GTFS
z = zipfile.ZipFile(GTFS)
routes = {r['route_id']: r for r in rd(z, 'routes.txt') if r['route_type'] in RT}
cal = {r['service_id']: r for r in rd(z, 'calendar.txt')}
cdx = collections.defaultdict(dict)
for r in rd(z, 'calendar_dates.txt'): cdx[r['service_id']][r['date']] = r['exception_type']
WD = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
import datetime
def active(sid, d):
    if d in cdx.get(sid, {}): return cdx[sid][d] == '1'
    c = cal.get(sid)
    if not c or not (c['start_date'] <= d <= c['end_date']): return False
    return c[WD[datetime.date(int(d[:4]), int(d[4:6]), int(d[6:])).weekday()]] == '1'
trips = {}
for t in rd(z, 'trips.txt'):
    if t['route_id'] not in routes: continue
    days = [d for d in DAYS if active(t['service_id'], d)]
    if days: trips[t['trip_id']] = dict(route=t['route_id'], dir=t['direction_id'], days=days, mode=MOD[routes[t['route_id']]['route_type']])
stops = {}
for s in rd(z, 'stops.txt'):
    if s['location_type'] not in ('0', ''): continue
    node = 'U' + s['asw_node_id'] if s['asw_node_id'] else s['stop_id']
    stops[s['stop_id']] = dict(node=node, name=s['stop_name'], lat=float(s['stop_lat']), lon=float(s['stop_lon']))
RAIL_TRIPS = set()
if MODE == 'bus':
    _rr = {r['route_id'] for r in rd(z, 'routes.txt') if r['route_type'] == '2'}
    RAIL_TRIPS = {t['trip_id'] for t in rd(z, 'trips.txt') if t['route_id'] in _rr}
rail_sids = set()
seq = collections.defaultdict(list)
for r in rd(z, 'stop_times.txt'):
    if r['trip_id'] in RAIL_TRIPS: rail_sids.add(r['stop_id'])
    if r['trip_id'] in trips and not (MODE == 'rail' and r['pickup_type'] == '1' and r['drop_off_type'] == '1'):   # rail: no pass-through timing points
        seq[r['trip_id']].append((int(r['stop_sequence']), r['stop_id']))
nodes = {}   # node -> name, lat/lon sums, platform ids
for tid, ss in seq.items():
    md = trips[tid]['mode']; nk = lambda s_: stops[s_]['node'] if md in ('bus', 'trolleybus') else stops[s_]['node'] + ':' + md
    ss.sort(); trips[tid]['stops'] = [nk(s) for _, s in ss]
    for _, s in ss:
        st = stops[s]; n = nodes.setdefault(nk(s), dict(name=st['name'], pl={}, mode='bus' if md == 'trolleybus' else md))
        n['pl'][s] = (st['lat'], st['lon'])
for k, n in nodes.items():
    n['lat'] = sum(a for a, b in n['pl'].values()) / len(n['pl']); n['lon'] = sum(b for a, b in n['pl'].values()) / len(n['pl'])
byname = collections.defaultdict(list)
for k, n in nodes.items(): byname[n['name']].append(k)

derived = {v['route_id']: v for v in json.load(open(DERIVED, encoding='utf-8'))['lines'].values()}

# Votice lines: the feed holds ~2 trips a day from 14 Dec; pid-regional uses its 2 Nov trips / pid.cz timetables
VOT = {}
try:
    T = json.load(open(f'{W}/pid-regional/oblasti/benesovsko/data/derived/trips.json', encoding='utf-8'))
    for L in ('532', '550', '553', '554', '564', '566', '569'):
        if L in T: VOT[L] = T[L]
except Exception as e: print('no Votice fallback', e)
def gkey(n): return re.sub(r',\s+', ',', n).strip()
allstops_byname = collections.defaultdict(list)
for sid, s in stops.items(): allstops_byname[gkey(s['name'])].append(sid)

# ------------------------------------------------------------------ save halts
czr = json.load(open(CZR, encoding='utf-8'))
halts = {}
for s in czr['stops']:
    halts[s['id']] = dict(id=s['id'], name=s['name'], x=s['pos']['x'], y=s['pos']['y'], types=s['station_types'],
                          lines=len(s.get('line_ids') or []), src='czr ' + czr['meta']['exported_at'][:10])
# bus-capable halts (owner + engine session, 6 Dec 2026): station_types counts a road stop that enables neither passengers nor
# mail as "truck", so a 0-capacity bus stand (Slivenec, Modřanská škola, Malostranské náměstí) is not listed as "bus". A halt is
# bus-capable when it has a road stop building that is a real platform (not parking, layover, supply or truck stop), or when a
# save road line with passengers (or no cargo yet) calls there.
NOT_PLATFORM = re.compile(r'^(parking_|Zasobovani|VZ-Stations-BusLayover|CarStop|TruckStop|truck_stop|CargoHighStop|classic_mailbox|DPMB_MHD_(Mail|Zn))|StandWait')
bus_added = collections.Counter()
for s in czr['stops']:
    h = halts[s['id']]
    if 'bus' in h['types']: continue
    if any(b.get('waytype') == 'road' and b.get('type') == 'stop' and not NOT_PLATFORM.search(b.get('name') or '') for b in s.get('buildings') or []):
        h['types'] = list(h['types']) + ['bus']; h['bus_from'] = 'platform'; bus_added['platform'] += 1
for l in czr['lines']:
    if l['type'] != 'road' or any(c != 0 for c in (l.get('goods_categories') or [])): continue
    for e in (l.get('schedule') or {}).get('entries', []):
        h = halts.get(e.get('halt_id'))
        if not h or e.get('depot'): continue
        h['bus_called'] = True
        if 'bus' not in h['types']:
            h['types'] = list(h['types']) + ['bus']; h['bus_from'] = 'line'; bus_added['line'] += 1
# a halt that is bus-capable only by a 0-capacity sign and that no save bus line calls (a sign by a station) is taken
# by name only when no other halt of that name is within the gate (Praskolesy, Rataje n.Sáz.: the bus halt, not the station)
def weak_bus(h): return h.get('bus_from') == 'platform' and not h.get('bus_called')
print('halts made bus-capable beyond station_types', dict(bus_added))
LX = json.load(open(LINES_EXP, encoding='utf-8'))
game_lines = collections.defaultdict(list)
new_halts = 0
for gl in LX['lines'] + LX.get('other_road_lines', []) + LX.get('trolleybus_lines', []):
    m = re.match(r'100(\d{3})\b', gl['name'])
    if m: game_lines[str(int(m.group(1)))].append(dict(id=gl['line_id'], name=gl['name'], state=gl['state'],
                                                       convoys=gl['convoy_count'], stops=gl.get('unique_halt_count'),
                                                       halts=[e['halt_id'] for e in gl.get('entries', []) if e.get('halt_id') is not None and not e.get('is_depot')]))
    for e in gl.get('entries', []):
        h = e.get('halt_id')
        if h is not None and h not in halts and e.get('halt_name') and not e.get('is_depot'):
            halts[h] = dict(id=h, name=e['halt_name'], x=e['pos']['x'], y=e['pos']['y'], types=['bus'], lines=1,
                            src='lines 2026-12-04'); new_halts += 1
print('halts', len(halts), 'new from 4 Dec export', new_halts)

def cands(name):
    out = []
    for part in re.split(r'/|<[^>]*>', name):
        p = re.sub(r'\([^)]*\)|\[[^\]]*\]|\{[^}]*\}', ' ', part).strip()
        p = re.sub(r'^Praha[,.]\s*', '', p)
        p = re.sub(r',\s+', ',', re.sub(r'\s+', ' ', p)).strip(' ,')
        if p and (MODE == 'rail' or not p.startswith('Praha-')): out.append(p)
    return out
def fold(x):
    x = unicodedata.normalize('NFKD', x).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9.,]+', ' ', x)).strip()
def toks(x): return re.findall(r'[a-z0-9]+\.?', fold(x))
ROMNUM = re.compile(r'^(?:[ivx]+|\d+)\.?$')   # "I." is not an abbreviation of "II." (Louňovice, audit 6 Dec 2026)
def ab(a, b):
    if a == b: return True
    if ROMNUM.match(a) and ROMNUM.match(b): return a.rstrip('.') == b.rstrip('.')   # "v." may still stand for "Vltavou"
    return (a.endswith('.') and b.rstrip('.').startswith(a[:-1])) or (b.endswith('.') and a.rstrip('.').startswith(b[:-1]))

def gtfs_key(n): return fold(re.sub(r'^Praha[,.]\s*', '', gkey(n)))
exact = collections.defaultdict(set)   # folded name -> halt ids
bytok = collections.defaultdict(list)  # (ntok, first token) -> (toks, hid)
for h in halts.values():
    for c in cands(h['name']):
        f = fold(c); exact[f].add(h['id'])
        t = toks(c)
        if t: bytok[(len(t), t[0][:3])].append((t, h['id']))
        # town repeated: "Brandýs n.L.-St.Bol.,Brandýs n.Labem,Pekárny" -> also first + last part
        parts = c.split(',')
        if len(parts) >= 3: exact[fold(parts[0] + ',' + parts[-1])].add(h['id'])

def name_hits(gname):
    f = gtfs_key(gname)
    if f in exact: return 'exact', exact[f]
    t = toks(re.sub(r'^Praha[,.]\s*', '', gkey(gname)))
    if not t: return None, set()
    hit = {hid for tt, hid in bytok.get((len(t), t[0][:3]), []) if all(ab(a, b) for a, b in zip(t, tt))}
    if hit: return 'abbrev', hit
    return None, set()

# ------------------------------------------------------------------ frame (real km -> tiles), local weighted affine
LAT0, LON0 = 49.9, 14.6
KX = 111.32 * math.cos(math.radians(LAT0)); KY = 111.13
def en(la, lo): return ((lo - LON0) * KX, (la - LAT0) * KY)
pairs = []
for k, n in nodes.items():
    kind, hs = name_hits(n['name'])
    if kind == 'exact' and len(hs) == 1 and len(byname[n['name']]) == 1:
        h = halts[next(iter(hs))]; e, nn = en(n['lat'], n['lon']); pairs.append((e, nn, h['x'], h['y']))
print('frame pairs', len(pairs))

def solve3(A, b):
    # 3x3 Gaussian elimination
    M = [row[:] + [bb] for row, bb in zip(A, b)]
    for i in range(3):
        p = max(range(i, 3), key=lambda r: abs(M[r][i]))
        if abs(M[p][i]) < 1e-12: return None
        M[i], M[p] = M[p], M[i]
        for r in range(3):
            if r != i:
                f = M[r][i] / M[i][i]
                for c in range(i, 4): M[r][c] -= f * M[i][c]
    return [M[i][3] / M[i][i] for i in range(3)]

def fit(P, e, n, k=25, skip=None):
    near = sorted(((pe - e) ** 2 + (pn - n) ** 2, i) for i, (pe, pn, _, _) in enumerate(P) if i != skip)[:k]
    if len(near) < 6: return None
    s2 = max(near[len(near) // 2][0], 4.0)
    A = [[0.0] * 3 for _ in range(3)]; bx = [0.0] * 3; by = [0.0] * 3
    for d2, i in near:
        w = math.exp(-d2 / (2 * s2)); pe, pn, px, py = P[i]; v = (pe - e, pn - n, 1.0)
        for a in range(3):
            bx[a] += w * v[a] * px; by[a] += w * v[a] * py
            for b in range(3): A[a][b] += w * v[a] * v[b]
    cx = solve3(A, bx); cy = solve3(A, by)
    if not cx or not cy: return None
    return cx[2], cy[2], (cx[0], cx[1], cy[0], cy[1])   # tile at (e,n), local jacobian

# robust: drop pairs whose leave-one-out prediction is far (wrong same-name pairs)
for rnd in range(2):
    keep, res = [], []
    for i, (e, n, x, y) in enumerate(pairs):
        f = fit(pairs, e, n, skip=i)
        if not f: keep.append(pairs[i]); continue
        r = math.hypot(f[0] - x, f[1] - y); res.append(r)
        if r < 40: keep.append(pairs[i])
    res.sort(); print('round', rnd, 'pairs', len(pairs), '-> kept', len(keep), 'LOO median tiles', res[len(res) // 2] if res else None,
                      'p90', res[int(len(res) * .9)] if res else None)
    pairs = keep
LOO = []
for i, (e, n, x, y) in enumerate(pairs):
    f = fit(pairs, e, n, skip=i)
    if f:
        jx0, jx1, jy0, jy1 = f[2]; det = abs(jx0 * jy1 - jx1 * jy0)
        LOO.append(math.hypot(f[0] - x, f[1] - y) / math.sqrt(det) if det else 0)   # km
LOO.sort()
frame_err = dict(pairs=len(pairs), loo_median_km=round(LOO[len(LOO) // 2], 2), loo_p90_km=round(LOO[int(len(LOO) * .9)], 2))
print('frame', frame_err)

def tile_km(e, n, hx, hy):
    f = fit(pairs, e, n)
    if not f: return None
    jx0, jx1, jy0, jy1 = f[2]; det = jx0 * jy1 - jx1 * jy0
    if not det: return None
    dx, dy = hx - f[0], hy - f[1]
    de = (jy1 * dx - jx1 * dy) / det; dn = (-jy0 * dx + jx0 * dy) / det
    return math.hypot(de, dn)

grids = {t: collections.defaultdict(list) for t in ('bus', 'tram', 'rail')}
for h in halts.values():
    for t in h['types']:
        if t in grids: grids[t][(h['x'] // 50, h['y'] // 50)].append(h)
def nearest_bus(e, n):
    f = fit(pairs, e, n)
    if not f: return None
    gx, gy = int(f[0]) // 50, int(f[1]) // 50; best = None
    for a in range(gx - 1, gx + 2):
        for b in range(gy - 1, gy + 2):
            for h in grid.get((a, b), []):
                d = tile_km(e, n, h['x'], h['y'])
                if d is not None and (best is None or d < best[0]): best = (d, h)
    return best


# ---------------------------------------------------------------- matching, in stages
FR = {}
def frame_at(k):
    if k not in FR:
        n = nodes[k]; e, nn = en(n['lat'], n['lon']); f = fit(pairs, e, nn)
        if f:
            jx0, jx1, jy0, jy1 = f[2]; det = jx0 * jy1 - jx1 * jy0
            FR[k] = (f[0], f[1], jx0, jx1, jy0, jy1, det) if det else None
        else: FR[k] = None
    return FR[k]
def km_from(k, hx, hy, off=(0.0, 0.0)):
    f = frame_at(k)
    if not f: return None
    px, py, jx0, jx1, jy0, jy1, det = f
    dx, dy = hx - px - off[0], hy - py - off[1]
    return math.hypot((jy1 * dx - jx1 * dy) / det, (-jy0 * dx + jx0 * dy) / det)
def nearby(k, r, off=(0.0, 0.0)):
    f = frame_at(k); grid = grids[nodes[k].get('mode', 'bus')]
    if not f: return []
    gx, gy = int(f[0] + off[0]) // 50, int(f[1] + off[1]) // 50; out = []
    for a_ in range(gx - 1, gx + 2):
        for b_ in range(gy - 1, gy + 2):
            for h in grid.get((a_, b_), []):
                d = km_from(k, h['x'], h['y'], off)
                if d is not None and d <= r: out.append((d, h))
    return sorted(out, key=lambda x: x[0])

SYN = [(r'\bautobusove (stanoviste|nadrazi)\b|\baut\.? ?(st|nadr)\b\.?|\ban\b', ' BUS '),
       (r'\bzeleznicni (stanice|zastavka)\b|\bvlakove nadrazi\b|\bzel\.? ?(st|zast)\b\.?|\bnadrazi\b|\bnadr\b\.?|\bzst\b', ' RAIL '),
       (r'\bnam(esti)?\b\.?', ' NAM '), (r'\brozc(esti)?\b\.?', ' ROZC '),
       (r'\bzakladni skola\b|\bzakl\.? ?sk\b\.?|\bzs\b|\bskola\b', ' SKOLA '), (r'\bobecni urad\b|\bobu\b|\bou\b|\bo\.u\.', ' OU '),
       (r'\bzemedelske druzstvo\b|\bzd\b', ' ZD '),
       (r'\b(hlavni|statni) silnice\b|\b(hl|st)\.? ?sil\b\.?', ' SIL '), (r'\bkostel\b|\bkost\.', ' KOSTEL '),
       (r'\bhostinec\b|\bhost\.', ' HOSTINEC '), (r'\bprumyslova zona\b|\bprum\.? ?zona\b', ' PZ '), (r'\bsidliste\b|\bsidl\.', ' SIDL '),
       (r'\bnemocnice\b|\bnem\.', ' NEM '), (r'\bn\.\s?', ' nad '), (r'\bp\.\s?', ' pod ')]
def canon(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'[,\-/]', ' , ', s)
    for p, r_ in SYN: s = re.sub(p, r_, s)
    return [t for t in re.findall(r'[a-z0-9]+\.?|[A-Z]+|,', s.replace(',', ' , ')) ]
def forms(name):
    """the name, and its parts after the municipality (a halt may drop it, or a GTFS stop may be the bare village)"""
    t = canon(name); out = [t]
    segs = [[]]
    for x in t:
        if x == ',': segs.append([])
        else: segs[-1].append(x)
    segs = [s_ for s_ in segs if s_]
    if len(segs) > 1:
        out.append([x for s_ in segs[1:] for x in s_]); out.append(segs[-1]); out.append(segs[0] + segs[-1])
    return [[x for x in f if x != ','] for f in out if f]
def tok_eq(a, b):
    return len(a) == len(b) and all(x == y or (x.endswith('.') and y.rstrip('.').startswith(x[:-1])) or (y.endswith('.') and x.rstrip('.').startswith(y[:-1])) for x, y in zip(a, b))
import difflib
GENERIC = {'ROZC', 'NAM', 'RAIL', 'BUS', 'SKOLA', 'OU', 'SIL', 'KOSTEL', 'HOSTINEC', 'obec', 'nad', 'u', 'pod', 'na', 'v', 'konecna', 'naves'}
def cj(s): return ' '.join(x.rstrip('.') for x in canon(s) if x != ',')
def R(a, b):
    ca, cb = [x for x in canon(a) if x != ','], [x for x in canon(b) if x != ',']
    if tok_eq(ca, cb): return 1.0
    return difflib.SequenceMatcher(None, cj(a), cj(b)).ratio()
def generic(s): return all(x in GENERIC for x in canon(s) if x != ',')
def split2(n):
    p = [x.strip() for x in n.split(',') if x.strip()]
    return (p[0], p[1:]) if p else ('', [])
def sim(gname, hname):
    g = re.sub(r'^Praha[,.]\s*', '', gkey(gname)); gt, gr = split2(g); best = 0.0
    for c in cands(hname):
        ht, hr = split2(c); s = 0.0
        if gr and hr:
            ts = R(gt, ht); G_ = ','.join(gr)
            rs = max(R(G_, ','.join(hr)), R(G_, hr[-1]), R(gr[-1], hr[-1]) if len(gr) > 1 else 0)
            if ts >= .8: s = rs
            elif rs >= .9 and not generic(G_): s = rs * .95                 # same stop, another municipality name
            elif len(hr) >= 1 and R(G_, ','.join([ht] + hr)) >= .9: s = .9
        elif gr and not hr:
            if R(gt, ht) >= .9: s = .7                                       # halt named after the village only
            if not generic(','.join(gr)): s = max(s, R(gr[-1], ht))         # "Štiřín" for "Kamenice,Štiřín"
        elif hr and not gr:
            if R(gt, ht) >= .9: s = .8
            if not generic(','.join(hr)): s = max(s, R(gt, hr[-1]))
        else:
            s = R(gt, ht)
        best = max(best, s)
    return best


# the Votice trips carry pid-regional's display names ("Votice, autobusové stanoviště"); find the GTFS stop ("Votice,aut.st.")
VOTN = {}
node_by_town = collections.defaultdict(set)
def tkey(t): return ' '.join(x.rstrip('.') for x in canon(t) if x != ',')
for sid, s in stops.items(): node_by_town[tkey(s['name'].split(',')[0])].add(s['node'])
node_any = {}
for sid, s in stops.items(): node_any.setdefault(s['node'], (s['name'], sid))
def vot_node(nm):
    if nm in VOTN: return VOTN[nm]
    town = tkey(re.sub(r'\s*\[[^\]]*\]', '', nm.split(',')[0])); best = (0, None)
    for k in node_by_town.get(town, ()):
        gname = nodes[k]['name'] if k in nodes else node_any[k][0]
        r_ = R(gkey(nm), gname)
        if r_ > best[0]: best = (r_, k)
    k = best[1] if best[0] >= .85 else None
    if k and k not in nodes:
        gname, sid = node_any[k]
        pl = {s_: (stops[s_]['lat'], stops[s_]['lon']) for s_, st in stops.items() if st['node'] == k}
        nodes[k] = dict(name=gname, pl=pl, mode='bus', lat=sum(a for a, b in pl.values()) / len(pl), lon=sum(b for a, b in pl.values()) / len(pl))
        byname[gname].append(k)
    VOTN[nm] = k
    return k

for L_, ts_ in (VOT.items() if MODE == 'bus' else ()):
    for t in ts_:
        for nm in t['stops']: vot_node(nm)
print('Votice names resolved', sum(1 for v in VOTN.values() if v), 'of', len(VOTN))
match = {}   # node -> dict(game_stop, how, considered)
def rec(h, how, d, extra=None):
    r = dict(id=h['id'], name=h['name'], x=h['x'], y=h['y'], est_km=round(d, 2))
    if h.get('bus_from'): r['bus_from'] = h['bus_from']
    if extra: r.update(extra)
    return dict(game_stop=r, match=how)
# A: name
for k, n in nodes.items():
    kind, hs = name_hits(n['name']); best = None
    for hid in hs:
        h = halts[hid]
        if not ((HT[nodes[k]['mode']] | ({'tram'} if nodes[k]['mode'] == 'bus' else set())) & set(h['types'])): continue
        d = km_from(k, h['x'], h['y'])
        if d is None or d > GATE: continue
        wk = (lambda h_: weak_bus(h_)) if nodes[k]['mode'] == 'bus' else (lambda h_: False)
        if best is None or (wk(h), d) < (wk(best[1]), best[0]): best = (d, h)
    if best: match[k] = rec(best[1], 'name', best[0], dict(name_rule=kind))
    elif best: match[k] = dict(game_stop=None, match=None, same_name_far=dict(id=best[1]['id'], name=best[1]['name'], est_km=round(best[0], 1)))
print('A name', sum(1 for m in match.values() if m['match']))
claimed = collections.defaultdict(set)
for k, m in match.items():
    if m['match']: claimed[m['game_stop']['id']].add(k)
# B: fuzzy (by meaning) among bus halts within 1.5 km
for k, n in nodes.items():
    if match.get(k, {}).get('match'): continue
    cs = []
    for d, h in nearby(k, 1.5 if MODE == 'bus' else 3.0):
        s = sim(n['name'], h['name'])
        if claimed.get(h['id']) and not any(sim(n['name'], nodes[o]['name']) > .8 for o in claimed[h['id']]): s -= .1
        cs.append((s, d, h))
    cs.sort(key=lambda x: (-x[0], x[1]))
    if cs and ((cs[0][0] >= .86 and cs[0][1] <= (1.5 if MODE == 'bus' else 3.0)) or (cs[0][0] >= .72 and cs[0][1] <= .6) or (cs[0][0] >= .7 and cs[0][1] <= .3)):
        s, d, h = cs[0]; match[k] = rec(h, 'fuzzy', d, dict(score=round(s, 2))); claimed[h['id']].add(k)
print('B fuzzy', sum(1 for m in match.values() if m['match'] == 'fuzzy'))

# B2 (bus): one halt for two real stops, and village stops matched to a station's name (audit 6 Dec 2026, simutrans-map pid-audit.json)
_st = collections.defaultdict(list)
for sid in rail_sids: _st[stops[sid]['name']].append((stops[sid]['lat'], stops[sid]['lon']))
STN = {n: (sum(a for a, b in v) / len(v), sum(b for a, b in v) / len(v)) for n, v in _st.items()}
RAILPART = re.compile(r'\[[^\]]*\b[SRLUPVTK]\d|<\d{3}|<>')
def hparts(h): return [x.strip() for x in h['name'].split('/') if x.strip()]
def real_km(a, b):
    (e1, n1), (e2, n2) = en(*a), en(*b); return math.hypot(e1 - e2, n1 - n2)
def own_part(k, h):
    """the stop's own name (abbreviations allowed) is a non-station part of the halt name"""
    t = toks(re.sub(r'^Praha[,.]\s*', '', gkey(nodes[k]['name'])))
    for p in hparts(h):
        if RAILPART.search(p): continue
        for c in cands(p):
            tt = toks(c)
            if len(tt) == len(t) and all(ab(a, b) for a, b in zip(t, tt)): return True
    return False
def stn_pos(p):
    n = re.sub(r'\[[^\]]*\]|<[^>]*>|\([^)]*\)|\\', '', p).strip()
    if n in STN: return n, STN[n]
    c = [x for x in STN if x.replace('-', ' ') == n.replace('-', ' ')]
    return (c[0], STN[c[0]]) if c else (None, None)
banned = collections.defaultdict(set)
def unmatch(k, why):
    hid = match[k]['game_stop']['id']; claimed[hid].discard(k); banned[k].add(hid)
    match[k] = dict(game_stop=None, match=None, unmatched=dict(id=hid, name=halts[hid]['name'], why=why))
if MODE == 'bus':
    # (a) a halt claimed by differently named stops: one owns it by its own name part; another more than 0.4 km away (real) is not that halt
    for hid, ks in list(claimed.items()):
        ks = [k for k in ks if match[k]['match'] in ('name', 'fuzzy')]
        if len({fold(nodes[k]['name']) for k in ks}) < 2: continue
        h = halts[hid]; owners = [k for k in ks if own_part(k, h)]
        if not owners: continue
        for k in ks:
            if k in owners: continue
            o = min(owners, key=lambda o: real_km((nodes[k]['lat'], nodes[k]['lon']), (nodes[o]['lat'], nodes[o]['lon'])))
            d = real_km((nodes[k]['lat'], nodes[k]['lon']), (nodes[o]['lat'], nodes[o]['lon']))
            if d > 0.4: unmatch(k, f'the halt is {nodes[o]["name"]} ({d:.2f} km away)')
    # (b) matched by the station part of a halt name ("X [S..] <..>", alone or "/ X, žel.st."): only if the stop is within 0.4 km of the station
    for k, m in list(match.items()):
        if m.get('match') not in ('name', 'fuzzy') or nodes[k]['mode'] != 'bus': continue
        h = halts[m['game_stop']['id']]; ps = hparts(h)
        R_ = [p for p in ps if RAILPART.search(p)]; B_ = [p for p in ps if not RAILPART.search(p)]
        if not R_ or own_part(k, h): continue
        rp = max(R_, key=lambda p: sim(nodes[k]['name'], p))
        if B_ and sim(nodes[k]['name'], rp) <= max(sim(nodes[k]['name'], p) for p in B_): continue
        sn, sp = stn_pos(rp)
        if sp is None: continue
        d = real_km((nodes[k]['lat'], nodes[k]['lon']), sp)
        if d > 0.4: unmatch(k, f'matched only the station name {sn}; the stop is {d:.2f} km from the station')
    print('B2 unmatched', sum(1 for m in match.values() if m.get('unmatched')))

# ------------------------------------------------------------------ lines, variants
built = json.load(open(BUILT, encoding='utf-8'))['sheets']
def built_state(slug, label):
    s = built.get(slug)
    if not s: return None
    at = [v.get('at') for v in s['lines'].values() if v.get('label') == label]
    return at[0] if at else False
RAIL_SHEETS = ['trains-pid', 's9-s2-r17-r49-ex7', 'trains-s4-to-s3', 'trains-s5-to-s4', 'trains-beroun-plzen-pribram',
               's75-beroun-rakovnik', 's49-hostivar-roztoky', 'local-trains-r49-benesov', 'local-trains-012-014-210-212-235',
               'local-trains-010-062-064-260', 'trains-long-distance', 'ex7-r17-praha-veseli', 'md-cr']
def rail_built(r, L):
    """(sheet slug, built): a sheet line whose label names the PID line ("S9 Milovice", "9 → 10", "5 + 6")"""
    sheets = ['prague-tram-peak-fleet'] if r['route_type'] == '0' else RAIL_SHEETS
    first = None
    for sl in sheets:
        s_ = built.get(sl)
        if not s_: continue
        for v in s_['lines'].values():
            if L in re.split(r'[\s→+]+', v.get('label', '')):
                return sl, v.get('at') or True
    return (sheets[0] if r['route_type'] == '0' else None), (False if r['route_type'] == '0' else None)
REGIONAL_ON_PRAGUE = {'301', '352', '396', '329', '312', '364', '366', '333', '318', '363', '325', '376', '378'}

byroute = collections.defaultdict(list)
for tid, t in trips.items():
    if t.get('stops'): byroute[t['route']].append(t)


LINES = []
for rid, r in sorted(routes.items(), key=lambda kv: (len(kv[1]['route_short_name']), kv[1]['route_short_name'])):
    ts = byroute.get(rid, [])
    if not ts: continue
    dv = derived.get(rid, {}); L = dv.get('label') or r['route_short_name']
    src_note = None
    pats = collections.Counter((t['dir'], tuple(t['stops'])) for t in ts if DAY in t['days'])
    day_used = DAY
    if not pats:
        for d in DAYS:
            pats = collections.Counter((t['dir'], tuple(t['stops'])) for t in ts if d in t['days'])
            if pats: day_used = d; break
    if L in VOT:
        add = collections.Counter()
        for t in VOT[L]:
            ks = []
            for nm in t['stops']:
                kk = vot_node(nm)
                if kk: ks.append(kk)
                else: print('Votice fallback: no GTFS stop for', L, repr(nm))
            if ks: add[('v', tuple(ks))] += 1
        if add:
            pats = add; src_note = ('the feed holds only ~2 trips a day on this line from 14 Dec; variants and trips are from the trips '
                                    'pid-regional uses (2 Nov trips or the pid.cz timetables of 13 Dec)')
    covered = set(); variants = []
    order = sorted(pats.items(), key=lambda kv: -kv[1])
    seen_dirs = set()
    for (d, sq), c in order:
        if d in seen_dirs: continue
        seen_dirs.add(d); variants.append((sq, c, 'main')); covered |= set(sq)
    rest = [(sq, c) for (d, sq), c in order if all(sq != v[0] for v in variants)]
    while True:
        best = max(rest, key=lambda sc: (len(set(sc[0]) - covered), sc[1]), default=None)
        if not best or not (set(best[0]) - covered): break
        variants.append((best[0], best[1], 'branch')); covered |= set(best[0]); rest.remove(best)
    prague_city = dv.get('why') == 'a Prague city line'
    if MODE == 'rail':
        slug, bst = rail_built(r, L)
        built_at = bst if isinstance(bst, str) else None; bst = bool(bst) if bst is not None else None
        LINES.append(dict(rid=rid, r=r, L=L, dv=dv, src_note=src_note, day=day_used, total=sum(pats.values()),
                          variants=variants, slug=slug, built=bst, built_at=built_at, gls=[]))
        continue
    slug = ('prague-trolleybus-peak-fleet' if r['route_type'] == '11' else
            'prague-bus-lines-check' if prague_city or L in REGIONAL_ON_PRAGUE else
            f"pid-{dv['oblast']}" if dv.get('oblast') else None)
    bst = built_state(slug, L) if slug else None
    if not bst and L in REGIONAL_ON_PRAGUE and dv.get('oblast'): bst = built_state(f"pid-{dv['oblast']}", L) or bst
    built_at = bst if isinstance(bst, str) else None; bst = bool(bst) if bst is not None else None
    gls = game_lines.get(L, []) if re.fullmatch(r'\d{3}', L) else []
    LINES.append(dict(rid=rid, r=r, L=L, dv=dv, src_note=src_note, day=day_used, total=sum(pats.values()),
                      variants=variants, slug=slug, built=bst, built_at=built_at, gls=gls))

def offset(sq, i):
    offs = []
    for j in list(range(i - 1, max(-1, i - 4), -1))[:3] + list(range(i + 1, min(len(sq), i + 4)))[:3]:
        m = match.get(sq[j])
        if m and m.get('match') in ('name', 'fuzzy', 'line', 'audit'):
            f = frame_at(sq[j])
            if f: offs.append((m['game_stop']['x'] - f[0], m['game_stop']['y'] - f[1], abs(j - i)))
    if not offs: return (0.0, 0.0), 0
    w = sum(1 / o[2] for o in offs)
    return (sum(o[0] / o[2] for o in offs) / w, sum(o[1] / o[2] for o in offs) / w), len(offs)
# C: the save's own line for this PID number calls, between the halts of the matched neighbouring stops, at a halt near the stop
def nbr(sq, i, step):
    j = i + step
    while 0 <= j < len(sq):
        m = match.get(sq[j])
        if m and m.get('match'): return m['game_stop']['id']
        j += step
    return None
def between(seq, p, q):
    """halts strictly between p and q on the game line's schedule (either direction, the schedule wraps)"""
    out = set()
    for s_ in (seq, seq[::-1]):
        n_ = len(s_)
        for i0 in [i for i, h in enumerate(s_) if h == p]:
            for d in range(1, n_):
                h = s_[(i0 + d) % n_]
                if h == q: out |= {s_[(i0 + e) % n_] for e in range(1, d)}; break
                if d > 12: break
    return out
onl = collections.defaultdict(set)
for _pass in range(2):
    for X in LINES:
        if not X['gls']: continue
        H = {h for g in X['gls'] for h in g['halts'] if h in halts}
        for sq, c, kind in X['variants']:
            for i, k in enumerate(sq):
                m = match.get(k)
                if m and m.get('match'):
                    if m['game_stop']['id'] in H: onl[k].add(X['L'])
                    continue
                p, q = nbr(sq, i, -1), nbr(sq, i, 1)
                if p is None and q is None: continue
                C_ = set()
                for g in X['gls']:
                    if p is not None and q is not None: C_ |= between(g['halts'], p, q)
                    else:
                        e_ = p if p is not None else q; hs_ = g['halts']
                        for i0 in [i for i, h in enumerate(hs_) if h == e_]:
                            C_ |= {hs_[j] for j in (i0 - 1, i0 + 1) if 0 <= j < len(hs_)}
                off, nb = offset(sq, i)
                cs = sorted((d, halts[h]) for h in C_ if h in halts and not claimed.get(h) and h not in banned[k]
                            for d in [km_from(k, halts[h]['x'], halts[h]['y'], off)] if d is not None and d <= .8)
                if cs:
                    d, h = cs[0]; match[k] = rec(h, 'line', d, dict(game_line=X['L'], score=round(sim(nodes[k]['name'], h['name']), 2)))
                    claimed[h['id']].add(k); onl[k].add(X['L'])
print('C line', sum(1 for m in match.values() if m.get('match') == 'line'))

# D: position, corrected by the offsets of the matched neighbours on the same variant
for X in LINES:
    for sq, c, kind in X['variants']:
        for i, k in enumerate(sq):
            if match.get(k, {}).get('match'): continue
            off, nb = offset(sq, i)
            if nb == 0: continue
            cs = [(d, h) for d, h in nearby(k, 0.3, off) if not claimed.get(h['id']) and h['id'] not in banned[k]]
            if cs:
                d, h = cs[0]; match[k] = rec(h, 'position', d, dict(neighbours=nb, score=round(sim(nodes[k]['name'], h['name']), 2)))
                claimed[h['id']].add(k)
print('D position', sum(1 for m in match.values() if m.get('match') == 'position'))
# AUDIT: verdicts checked by hand (audit of 6 Dec 2026, simutrans-map tools/corridor/pid-audit.json); GTFS node -> halt id or None (missing)
AUDIT_MISSING = {
    'U9674': 'Bratkovice,Dominikální Paseky: its halt is line 531\'s Dominikální Paseky,rozc., 1.1 km away',
    'U32536': 'Chotoviny: the halt is the station (Chotoviny,vlakové nádraží), 0.8 km away',
    'U32353': 'Jičíněves,Žitětín: the halt is Bartoušov station, 0.9 km away',
    'U2412': 'Klučov: the halt is the station / Klučov,u mlýna, 0.67 km away', 'U1594': 'Krhanice: the halt is the station, 0.9 km away',
    'U4973': 'Králův Dvůr,škola: the halt is Králův Dvůr,Počaply,škola, 1.0 km away', 'U3316': 'Liběchov: the halt is the station, 1.05 km away',
    'U2010': 'Louňovice,II.hráz: the halt is Louňovice,I.hráz, 0.8 km away', 'U3010': 'Mokrovraty: the halt is the station, 0.84 km away',
    'U6469': 'Nepřevázka: the halt is the station / Nepřevázka,křižovatka, 0.9 km away', 'U9986': 'Ratboř: the halt is Ratboř,žel.st., 0.53 km away',
    'U6340': 'Rokytá,Dolní Rokytá,ObÚ: the halt is Dolní Rokytá,rozc., 1.7 km away', 'U3172': 'Stratov: the halt is Ostrá,Šnepov,odb., 1.0 km away',
    'U1728': 'Čisovice: the halt is the station / Čisovice,žel.st., 0.7 km away', 'U31085': 'Turnov,Šroubárny: "II samoobsluha" is another place, on no save line',
    'U6802': 'Říčany,Strašín,Pampelišková: the halt is Pastelkov, 0.66 km away', 'U7487': 'Drhovy,Homole: the halt is another stop',
    'U7376': 'Kolín,V Kasárnách: the halt is another stop', 'U9492': 'Ledeč n.Sáz.,rozc.k žel.st.: the halt is another stop',
    'U2583': 'Přezletice,Panská pole: the halt is another stop', 'U4099': 'Roztoky,Maxmiliánka: the halt is another stop',
    'U9291': 'Stochov,Slovanka II: the halt is another stop', 'U2713': 'Středočeská: the halt is another stop',
    'U2607': 'Zapova: Bertramka is its own stop', 'U2356': 'Úvaly,U Přeložky: the halt is another stop', 'U2605': 'Škola Poštovka: the halt is another stop'}
AUDIT_HALT = {'U6644': (7852, 'Kolín,PZKO CEVA = "Kolín, PZKO-Gefco" (GEFCO is now CEVA)'),
              'U5982': (7850, 'Kolín,Retailpark Ovčáry = "Kolín, PZKO-OC" (obchodní centrum)'),
              'U6341': (9789, 'Rokytá,Horní Rokytá,has.zbroj. = "Rokytá, Horní Rokytá" (its line match leaned on the wrong ObÚ match)')}
AUDIT_BUILT = {'U2708:tram': 'Modřanský vodojem, on save tram 17', 'U5964': 'Jirny, DHL, on save line 354', 'U4245': 'Tukové závody, on save line 617 in this place',
               'U5107': 'Na Vyšehřadě, on save line 525 in this place', 'U6233': 'U Mlýna, on save lines 713/723-726 in this place',
               'U5211': 'Štorchova, a typo-level name', 'U9452': 'Kněžmost, žel.st., on save line 714 in this place'}
for k in list(AUDIT_HALT) + list(AUDIT_MISSING):
    if k in nodes and match.get(k, {}).get('game_stop'): claimed[match[k]['game_stop']['id']].discard(k)
for k, why in AUDIT_MISSING.items():
    if k in nodes: match[k] = dict(game_stop=None, match=None, audit='missing: ' + why)
for k, (hid, why) in AUDIT_HALT.items():
    if k in nodes and hid in halts:
        d = km_from(k, halts[hid]['x'], halts[hid]['y']); match[k] = rec(halts[hid], 'audit', d or 0, dict(audit='built: ' + why)); claimed[hid].add(k)
AUDIT_OWNER = {'U2711': 'Slivenec, line 104', 'U76': 'Modřanská škola, line 117', 'U361': 'Malostranské náměstí, line 194'}
for k, why in AUDIT_BUILT.items():
    if match.get(k, {}).get('game_stop'): match[k]['game_stop']['audit'] = 'built, checked by hand: ' + why
for k, why in AUDIT_OWNER.items():
    if match.get(k, {}).get('game_stop'): match[k]['game_stop']['audit'] = 'built, confirmed by the owner in game: ' + why
print('AUDIT', len(AUDIT_MISSING), 'missing,', len(AUDIT_HALT), 'halts fixed,', len(AUDIT_BUILT) + len(AUDIT_OWNER), 'confirmed')
# E: lines the owner ticked as built after the save export: their stops are built, the export just predates them
for X in LINES:
    if X['built_at'] and X['built_at'] > '2026-12-04':
        for sq, c, kind in X['variants']:
            for k in sq:
                if not match.get(k, {}).get('match') and not match.get(k, {}).get('audit'): match[k] = dict(game_stop=None, match='ticked', ticked=dict(line=X['L'], at=X['built_at']))
print('E ticked', sum(1 for m in match.values() if m.get('match') == 'ticked'))
CONS = {}
for X in LINES:
    for sq, c, kind in X['variants']:
        for i, k in enumerate(sq):
            if match.get(k, {}).get('match') or k in CONS: continue
            off, nb = offset(sq, i)
            CONS[k] = [dict(id=h['id'], name=h['name'], x=h['x'], y=h['y'], types=h['types'], est_km=round(d, 2), score=round(sim(nodes[k]['name'], h['name']), 2),
                            claimed_by=sorted(nodes[o]['name'] for o in claimed.get(h['id'], ())))
                       for d, h in nearby(k, 1.5, off)[:4]]

def stop_rec(k):
    n = nodes[k]; m = match.get(k) or {}
    r = dict(name=n['name'], lat=round(n['lat'], 6), lon=round(n['lon'], 6), gtfs_id=k, gtfs_platforms=sorted(n['pl']),
             game_stop=m.get('game_stop'), match=m.get('match'))
    if onl.get(k): r['on_game_line'] = sorted(onl[k])
    if not m.get('match'):
        r['considered'] = CONS.get(k, [])
        if m.get('same_name_far'): r['same_name_far'] = m['same_name_far']
        if m.get('unmatched'): r['unmatched'] = m['unmatched']
        if m.get('audit'): r['audit'] = m['audit']
    return r
def town(nm): return nm.split(',')[0] if ',' in nm else ('Praha' if not re.search(r'[,]', nm) else nm)

out_lines = []; stretches = []
for X in LINES:
    L, r, dv = X['L'], X['r'], X['dv']
    vs = []; allk = set(); seen_runs = set()
    for sq, c, kind in X['variants']:
        allk |= set(sq)
        vname = f"{nodes[sq[0]]['name']} – {nodes[sq[-1]]['name']}"
        vs.append(dict(name=vname, kind=kind, trips_per_day=c, stops=[stop_rec(k) for k in sq]))
        i = 0
        while i < len(sq):
            if match.get(sq[i], {}).get('match'): i += 1; continue
            j = i
            while j < len(sq) and not match.get(sq[j], {}).get('match'): j += 1
            run = tuple(sq[i:j]); key = frozenset(run)
            if key not in seen_runs:
                seen_runs.add(key)
                stretches.append(dict(line=L, oblast=dv.get('oblast'), variant=vname, after=nodes[sq[i - 1]]['name'] if i else None,
                                      before=nodes[sq[j]]['name'] if j < len(sq) else None, stops=[nodes[k]['name'] for k in run]))
            i = j
    miss = sorted({nodes[k]['name'] for k in allk if not match.get(k, {}).get('match')})
    out_lines.append(dict(line=L, route_id=X['rid'], long_name=r['route_long_name'], mode=MOD[r['route_type']],
                          night=r['is_night'] == '1', substitute=r['is_substitute_transport'] == '1', regional=r['is_regional'] == '1',
                          oblast=dv.get('oblast'), oblast_why=dv.get('why'), sheet=X['slug'], built_in_game=X['built'], built_ticked_at=X['built_at'],
                          game_line_ids=[{k_: v for k_, v in g.items() if k_ != 'halts'} for g in X['gls']],
                          trips_per_day=X['total'], day=X['day'], source_note=X['src_note'],
                          stops_total=len(allk), stops_built=len(allk) - len(miss),
                          weak_matches=sum(1 for k in allk if match.get(k, {}).get('match') in ('line', 'position')),
                          missing_stops=miss, variants=vs))
# missing stops by place (municipality), with the lines that call there
byplace = collections.defaultdict(lambda: dict(stops=set(), lines=set(), oblast=collections.Counter()))
for l in out_lines:
    for v in l['variants']:
        for s in v['stops']:
            if not s['match']:
                p = byplace[town(s['name'])]; p['stops'].add(s['name']); p['lines'].add(l['line']); p['oblast'][l['oblast']] += 1
missing_by_place = sorted(({'place': k, 'oblast': v['oblast'].most_common(1)[0][0], 'stops': sorted(v['stops']), 'lines': sorted(v['lines'], key=lambda x: (len(x), x))}
                           for k, v in byplace.items()), key=lambda x: (-len(x['stops']), x['place']))

full = [l for l in out_lines if not l['missing_stops']]
doc = dict(
    timetable=('PID GTFS downloaded 3 Dec 2026 (feed 3-16 Dec), the timetable valid from Sun 13 Dec 2026 (JŘ 2027): trips of services '
               'running 13-16 Dec; trips_per_day on Tue 15 Dec 2026 (a school weekday, pid-regional\'s service day; lines with no '
               'trips that day use the first of 13-16 Dec, field "day"). ' + ('Bus (route_type 3) and trolleybus (11) lines: Prague city, '
               'regional, night and substitute; trams, metro, rail, ferries in pid-lines-rail.json / not included. Votice lines 532/550/553/554/564/566/569: '
               'see source_note.' if MODE == 'bus' else 'Tram (route_type 0) and rail (2) lines: every PID tram line and every train '
               'in the PID feed (S, R, U, Ex/R long-distance trains integrated in PID; trains not in PID are not in the feed). A stop counts '
               'only against halts of its own kind: tram stops against halts with "tram", stations against halts with "rail". Metro, ferries, funicular not included.')),
    save=('FORK-CZR-VZ-platforms: the simutrans-map export czr.json (exported %s, %d halts) plus %d halts first seen '
          'in the road-line export of 2026-12-04 08:24 (praha-bus/data/raw/game/2026-12-04-0824). Stops built after 4 Dec 08:24 '
          'show as missing unless their line was ticked after the export (match "ticked"). Regenerate with a fresh export: Simutrans-Timetable pipeline/pid-regional/scripts/09_map_stops.py.' % (czr['meta']['exported_at'], len(czr['stops']), new_halts)),
    method=dict(
        match=('stop.match, in this order (a stop keeps the first that fits): '
               '"name" = a " / " part of a halt name, with [..], (..), {..}, <..> and a leading "Praha, " dropped, equals the GTFS name '
               '(diacritics, case, spacing folded; abbreviations as prefixes, st.sil. = státní silnice; also town + last part when the halt '
               'repeats the town), and the halt is within 3 km of the real stop by the frame (name_rule exact/abbrev); '
               '"fuzzy" = by meaning among bus halts within 1.5 km: nám./žel.st./aut.st./rozc./ZŠ/ObÚ/ZD/hl.sil. read as the words they '
               'stand for, the municipality compared on its own (a halt under another municipality name, or without it: "Štiřín" for '
               '"Kamenice,Štiřín", or named after the village only), typos by string similarity (score; accepted at >= 0.86 within 1.5 km, '
               '>= 0.72 within 0.6 km, >= 0.7 within 0.3 km); '
               '"line" = the save line of the same PID number (100NNN) calls, between the halts of the neighbouring matched stops, at an '
               'unclaimed halt within 0.8 km (game_stop.game_line; score = name similarity, often low: the owner\'s own names); '
               '"position" = an unclaimed bus halt within 0.3 km of where the stop should be, the frame corrected by the offsets of the '
               'matched neighbouring stops of the same variant (weakest; check the score); '
               '"audit" = the halt set by hand in the audit of 6 Dec 2026 (game_stop.audit says why; game_stop.audit on other matches = checked by hand or confirmed by the owner in game); '
               'a halt is bus-capable when the export lists a bus stand, or has a road stop building that is a real platform (0-capacity signs included; not parking, layover, supply or truck stops), or a save bus line calls there (game_stop.bus_from = "platform" / "line" when only these make it bus-capable; a halt with only a sign and no bus line yields to another halt of the name); '
               'a stop is NOT matched (null, field "unmatched" or "audit") when (bus) its halt belongs to another, differently named stop whose own name is on the halt and which is more than 0.4 km away (real), '
               'or it matched only the station part ("X [S..] <..>") of a halt name and lies more than 0.4 km from that station, or the audit judged it missing; '
               'abbreviations never cross numbers (I. is not II.); '
               '"ticked" = the line was ticked as built in built.json after the export (MHD Benešov 2 and 4, 6 Dec): its stops count as '
               'built though the export lacks them; '
               'null = none of these: "considered" lists the four nearest bus halts (offset-corrected est_km, name score, claimed_by = '
               'GTFS stops already matched to that halt), "same_name_far" a same-name halt too far away. '
               'on_game_line = the halt of the stop is on the save line of that PID number.'),
        position=('frame real km -> tiles: local weighted affine fitted to the unique exact-name pairs (%d pairs; leave-one-out error '
                  'median %.2f km, 90th percentile %.2f km). est_km are frame estimates, not exact.' % (frame_err['pairs'], frame_err['loo_median_km'], frame_err['loo_p90_km'])),
        built_in_game=('simutrans-timetable data/built.json (pulled 6 Dec): true = ticked as built from its sheet (built_ticked_at = the '
                       'day), false = the sheet is recorded and the line is not ticked (the save may still hold an older line of that '
                       'number: game_line_ids), null = no sheet (lines into other regions, a few town lines).'),
        game_line_ids='save road lines named 100NNN (PID number NNN) in the 4 Dec export; town lines (MHD …) are not keyed (the save\'s 205001… are Mladá Boleslav lines).',
        variants='per line: the most frequent stop pattern of each direction ("main"), then the patterns that add stops no earlier variant serves ("branch"), most new stops first; short-turns that add nothing are left out.',
        missing_stretches='per line and variant, each run of consecutive unmatched stops, with the last matched stop before (after) and the first after (before); a run seen on an earlier variant of the line is not repeated.',
        missing_by_place='unmatched stops grouped by municipality (the GTFS name before the first comma; Prague stops have no comma and are "Praha").'),
    counts=dict(lines=len(out_lines), fully_built=len(full), with_missing=len(out_lines) - len(full),
                fully_built_firm=sum(1 for l in full if not l['weak_matches']),
                stops=len(nodes), stops_built=sum(1 for m in match.values() if m.get('match')),
                by_match=dict(collections.Counter(m.get('match') for m in match.values() if m.get('match')))),
    missing_by_place=missing_by_place, missing_stretches=stretches,
    lines=out_lines)
json.dump(doc, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(doc['counts'])

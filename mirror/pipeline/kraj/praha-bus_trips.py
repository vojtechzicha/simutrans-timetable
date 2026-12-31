"""The trips of every line on the Prague bus sheet, read from the feed and day its card was made from (pipeline/praha-bus, state
2026-12-13, as published on 10 Dec 2026), for the stop lists of the per-kraj page "Praha: buses".
    python3 -I kraj/praha-bus_trips.py [--cache DIR]  ->  DIR/praha-bus_trips.json  (DIR defaults to kraj/data; praha-bus_stops.py and
    praha-bus_switch.py run it when the file is missing)

Which feed and day each line was read from is the state's own rule (praha-bus/scripts/02_gtfs_lines.py, not run here, only copied):
  base: PID GTFS export of 29 Sep 2026, Wed 30 Sep;  state.gtfs_lines_from lines and the X lines / IKEA / AE / BB1 / BB2 ("x_lines"):
  export of 2 Nov 2026, Wed 4 Nov;  state.gtfs_lines_later: export of 2 Dec 2026, Tue 15 Dec (and 378 from the 4 Jan 2027 drafts), export of 31 Dec 2026, Tue 12 Jan 2027;
  BusAir: its JDF line file (state.jdf_lines). A line in several lists takes the last one, as the pipeline applies them in order.
Companion lines of a card (state.regional: through 174 -> 301 / 352, 186 -> 396; pooled 111 + 329, 161 + 312, 195 + 158, BB1 + BB2,
236 + 235, 364 + 366; through_block 318 + 448) are read the same way and joined as the pipeline joins them (through: the regional trip
continues the city trip at the same stop and minute; through_block: the trip of the same PID block at the same stop, up to 5 min later).
A line the page reads on a newer export than the state does (PAGE_FEED): 104 stops differently on Tue 15 Dec 2026, with no works notice (Pod Trpcem both
ways, Do Chuchle towards Klukovice, also in the export of 3 Dec; its exact afternoon departures are unchanged, data/praha-bus_feedcheck.json,
and its running times too: 24 min each way 15:00-17:59 on 30 Sep and 15 Dec, so the round of 60 min keeps 2 buses), so by
kb/rules/city-fleet-sheets.md it is a changed line and its stop list is that of Tue 15 Dec. The state keeps 100-108 on 30 Sep as "frozen"
(gtfs_lines_later._why), although frozen_cards is false since 2 Dec; FEED stays the state's (praha-bus_feedcheck.py reads it)."""
import collections, csv, datetime, io, json, os, sys, zipfile
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PB = os.path.join(PIPE, 'praha-bus'); RAW = os.path.join(PB, 'data', 'raw')
S = json.load(open(os.path.join(PB, 'states', '2026-12-13.json'), encoding='utf-8'))
G = json.load(open(os.path.join(PB, 'data', 'derived', '2026-12-13', 'gtfs_lines.json'), encoding='utf-8'))['lines']
OUT = sys.argv[sys.argv.index('--cache') + 1] if '--cache' in sys.argv else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')

def mins(t): h, m = t.split(':')[:2]; return int(h) * 60 + int(m)

def feed_trips(zpath, sd, names):
    """trips of the bus routes named in `names` on service date sd: {route_short_name: [dict(seq, tm, o, d, dep, arr, dir, block, id)]}
    (praha-bus 02_gtfs_lines.feed_trips, plus block_id and trip_id)"""
    z = zipfile.ZipFile(zpath); rd = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8-sig'))
    rids = {r['route_id']: r['route_short_name'] for r in rd('routes.txt') if r['route_type'] in ('3', '11') and r['route_short_name'] in names}
    cal = {r['service_id']: r for r in rd('calendar.txt')}
    cd = collections.defaultdict(dict)
    for r in rd('calendar_dates.txt'): cd[r['service_id']][r['date']] = r['exception_type']
    wd = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday'][datetime.date(int(sd[:4]), int(sd[4:6]), int(sd[6:])).weekday()]
    def active(sid):
        e = cd[sid].get(sd)
        if e: return e == '1'
        c = cal.get(sid); return bool(c) and c['start_date'] <= sd <= c['end_date'] and c[wd] == '1'
    trips = {t['trip_id']: t for t in rd('trips.txt') if t['route_id'] in rids and active(t['service_id'])}
    stops = {r['stop_id']: r['stop_name'].replace('\xa0', ' ') for r in rd('stops.txt')}
    st = collections.defaultdict(list)
    for r in rd('stop_times.txt'):
        if r['trip_id'] in trips: st[r['trip_id']].append((int(r['stop_sequence']), r['stop_id'], r['departure_time'], r['arrival_time']))
    by = collections.defaultdict(list)
    for tid, rs in st.items():
        rs.sort(); seq = []; tm = []
        for _, sid, dt, _ in rs:
            nm = stops[sid]
            if not seq or seq[-1] != nm: seq.append(nm); tm.append(mins(dt))
        t = trips[tid]
        by[rids[t['route_id']]].append(dict(seq=seq, tm=tm, o=seq[0], d=seq[-1], dep=mins(rs[0][2]), arr=mins(rs[-1][3]), dir=t['direction_id'],
                                            block=t.get('block_id', ''), id=tid))
    return by

def jdf_trips(path, sd, names):
    """praha-bus 02_gtfs_lines.jdf_trips, copied"""
    z = zipfile.ZipFile(path); nm = {n.lower(): n for n in z.namelist()}
    def rows(f):
        b = z.read(nm[f.lower()]) if f.lower() in nm else b''
        for enc in ('cp1250', 'utf-8'):
            try: t = b.decode(enc); break
            except UnicodeDecodeError: pass
        return [[x for x in r] for r in csv.reader(io.StringIO(t.replace('";\r\n', '"\n').replace('";\n', '"\n')))]
    day = datetime.date(int(sd[:4]), int(sd[4:6]), int(sd[6:]))
    dmy = lambda x: datetime.date(int(x[4:]), int(x[2:4]), int(x[:2])) if x else None
    code = {r[0]: r[1] for r in rows('Pevnykod.txt')}
    stop = {r[0]: names.get(f'{r[1]},{r[2]},{r[3]}', r[3] or r[2] or r[1]) for r in rows('Zastavky.txt')}
    tc_stop = {r[1]: r[3] for r in rows('Zaslinky.txt')}
    cas = collections.defaultdict(list)
    for r in rows('Caskody.txt'): cas[r[1]].append((r[4], dmy(r[5]), dmy(r[6]) or dmy(r[5])))
    runs = {}
    for r in rows('Spoje.txt'):
        sp = r[1]; syms = {code.get(c) for c in r[2:12] if c}
        days = {str(d) for d in range(1, 8)} & syms
        if 'X' in syms: days |= {'1', '2', '3', '4', '5'}
        if '+' in syms: days.add('7')
        ok = not days or str(day.isoweekday()) in days
        cs = cas.get(sp, [])
        if any(t == '3' for t, _, _ in cs): ok = any(t == '3' and a <= day <= b for t, a, b in cs)
        if any(t == '1' for t, _, _ in cs): ok = ok and any(t == '1' and a <= day <= b for t, a, b in cs)
        if any(t == '4' and a <= day <= b for t, a, b in cs): ok = False
        if any(t == '2' and a <= day <= b for t, a, b in cs): ok = True
        runs[sp] = ok
    st = collections.defaultdict(list)
    for r in rows('Zasspoje.txt'):
        sp = r[1]
        if not runs.get(sp): continue
        arr, dep = r[10], r[11]
        t = next((x for x in (dep, arr) if x.isdigit()), None)
        if t is None: continue
        a = next((x for x in (arr, dep) if x.isdigit()), t)
        st[sp].append((int(r[2]), stop[tc_stop[r[2]]], int(t[:2]) * 60 + int(t[2:]), int(a[:2]) * 60 + int(a[2:])))
    out = []
    for sp, rs in st.items():
        rs.sort(key=lambda x: x[0])
        if int(sp) % 2 == 0: rs.reverse()
        seq = [x[1] for x in rs]; tm = [x[2] for x in rs]
        out.append(dict(seq=seq, tm=tm, o=seq[0], d=seq[-1], dep=rs[0][2], arr=rs[-1][3], dir='0' if int(sp) % 2 else '1', block='', id='jdf:' + sp))
    return out

RG = S['regional']
COMP = collections.defaultdict(list)
for how in ('through', 'pooled', 'through_block'):          # through_block (448 -> 318 at Řitka, 17 Dec 2026): joined by PID's block id
    for C, Rs in RG.get(how, {}).items():
        if not C.startswith('_'): COMP[C] += [(how, R) for R in Rs]
LINES = sorted(set(G) | {R for v in COMP.values() for _, R in v})
# feed of each line, in the pipeline's order of application
FEED = {L: (S['gtfs']['raw'], S['gtfs']['service_date']) for L in LINES}
XL = S['x_lines']
for L in LINES:
    if L in S['gtfs_lines_from']['lines'] or (L.startswith('X') and L[1:].isdigit()) or L in XL.get('also', []):
        FEED[L] = (S['gtfs_lines_from']['raw'], S['gtfs_lines_from']['service_date'])
for GX in S['gtfs_lines_later']:
    for L in GX['lines']:
        if L in FEED: FEED[L] = (GX['raw'], GX['service_date'])
for L in LINES:                                  # the state's own record of the day each card line was read for
    if L in G and G[L].get('service_date') and G[L]['service_date'] != FEED[L][1] and L not in S.get('jdf_lines', {}):
        print('day differs from gtfs_lines.json:', L, FEED[L], G[L]['service_date'])

PAGE_FEED = {'104': ('2026-12-02', '20261215')}

if __name__ == '__main__':
    out = {}
    by_feed = collections.defaultdict(set)
    for L, f in dict(FEED, **PAGE_FEED).items():
        if L in S.get('jdf_lines', {}): continue
        by_feed[f].add(L)
    for (raw, sd), names in sorted(by_feed.items()):
        z = os.path.join(RAW, 'gtfs', raw, 'gtfs.zip'); print('reading', raw, sd, len(names), 'lines', flush=True)
        by = feed_trips(z, sd, names)
        for L in names: out[L] = dict(feed=raw, day=sd, trips=by.get(L, []))
    for L, J in S['jdf_lines'].items():
        if L.startswith('_'): continue
        out[L] = dict(feed=J['raw'], day=J['service_date'], trips=jdf_trips(os.path.join(RAW, J['raw']), J['service_date'], J.get('stop_names', {})))
    miss = [L for L in LINES if not out.get(L, {}).get('trips')]
    print('lines', len(out), 'without trips:', miss)
    os.makedirs(OUT, exist_ok=True); json.dump(out, open(os.path.join(OUT, 'praha-bus_trips.json'), 'w', encoding='utf-8'), ensure_ascii=False)

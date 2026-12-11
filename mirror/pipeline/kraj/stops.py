"""Stops of a Simutrans line in a city feed, both ways: the sequence most trips of the afternoon run between the two ends of a
schedule row. GTFS only (DPMO, PMDP, IDS JMK, PID share the layout)."""
import collections, csv, io, zipfile, datetime as dt, re, unicodedata
def norm(s): return re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()).strip()
def load(zp, day, routes):
    z = zipfile.ZipFile(zp); T = lambda f: csv.DictReader(io.TextIOWrapper(z.open(f), 'utf-8-sig'))
    d = dt.date.fromisoformat(day); wd = 'monday tuesday wednesday thursday friday saturday sunday'.split()[d.weekday()]; ymd = d.strftime('%Y%m%d')
    on = {r['service_id'] for r in T('calendar.txt') if r[wd] == '1' and r['start_date'] <= ymd <= r['end_date']} if 'calendar.txt' in z.namelist() else set()
    for r in T('calendar_dates.txt'):
        if r['date'] == ymd: (on.add if r['exception_type'] == '1' else on.discard)(r['service_id'])
    rt = {r['route_id']: r['route_short_name'] for r in T('routes.txt') if r['route_short_name'] in routes}
    tr = {r['trip_id']: rt[r['route_id']] for r in T('trips.txt') if r['route_id'] in rt and r['service_id'] in on}
    nm = {r['stop_id']: r['stop_name'] for r in T('stops.txt')}
    S = collections.defaultdict(list)
    for r in T('stop_times.txt'):
        if r['trip_id'] in tr:
            h, m = (r['departure_time'] or r['arrival_time']).split(':')[:2]; S[r['trip_id']].append((int(r['stop_sequence']), nm[r['stop_id']], int(h) * 60 + int(m)))
    out = collections.defaultdict(list)
    for t, v in S.items(): v.sort(); out[tr[t]].append([(n, m) for _, n, m in v])
    return out
def between(trips, a, b, lo=780, hi=1140):
    """most common stop list from a to b: [(stops, how many trips)], afternoon first"""
    na, nb = norm(a), norm(b)
    def part(t):
        ns = [norm(x) for x, _ in t]
        i = next((k for k, x in enumerate(ns) if x == na), None)
        if i is None: return None
        j = next((k for k in range(len(ns) - 1, i, -1) if ns[k] == nb), None)
        return (tuple(x for x, _ in t[i:j + 1]), t[i][1]) if j else None
    P = [p for p in map(part, trips) if p]
    c = collections.Counter(s for s, m in P if lo <= m < hi) or collections.Counter(s for s, _ in P)
    return c.most_common()

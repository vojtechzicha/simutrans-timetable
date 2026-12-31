"""Stops to build for every card of "Brno: trams, trolleybuses" -> data/brno-koleje_stops.json
{card id: [{sim, line, fr, to, stops, times, other, src}]}

python3 -I kraj/brno_koleje_stops.py

Rows: the 15 Dec 2026 states of the two Brno pipelines (../brno/data/derived/2026-12-15/timetable.json, ../brno-trolleybus/data/derived/
2026-12-15/timetable.json). Trips: the workday trips of the IDS JMK feed of 18 Dec 2026 (../brno/data/raw/gtfs/2026-12-18-workday, made by
../brno/scripts/gtfs_workday.py), the timetable from 13 Dec that both states read.
A row's variant is the one its own typed minutes run: the trips of the row's ends (the tram state's stop_alias applied to the ends only)
that leave at the row's real minutes inside its fit window. The commonest stop list among them is the variant; every other list of those
ends in 15:00-17:59 is named with its times. The listed stops are the feed's own names, so an alias never hides a stop (line 10 ends at
Vozovna Komín and leaves from Komín, smyčka: both are listed). Consecutive stops of one name are typed once."""
import collections, csv, io, json, os, re, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
STATE = '2026-12-15'; TRAM_STATE = '2027-01-12'
FEED = os.path.join(PIPE, 'brno', 'data', 'raw', 'gtfs', '2026-12-30', 'gtfs.zip'); DAY = '20270112'
SRC = 'IDS JMK feed of 30 Dec 2026, trips of Tue 12 Jan 2027'
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
mins = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
load = lambda *p: json.load(open(os.path.join(PIPE, *p), encoding='utf-8'))

def feed():
    z = zipfile.ZipFile(FEED); T = lambda f: csv.DictReader(io.TextIOWrapper(z.open(f), 'utf-8-sig'))
    rt = {r['route_id']: r['route_short_name'] for r in T('routes.txt')}
    dow = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday'][__import__('datetime').date(int(DAY[:4]), int(DAY[4:6]), int(DAY[6:])).weekday()]
    on = {r['service_id'] for r in T('calendar.txt') if r[dow] == '1' and r['start_date'] <= DAY <= r['end_date']}
    for r in T('calendar_dates.txt'):
        if r['date'] == DAY: (on.add if r['exception_type'] == '1' else on.discard)(r['service_id'])
    kind = {r['route_id']: r['route_type'] for r in T('routes.txt')}
    tr = {r['trip_id']: rt[r['route_id']] for r in T('trips.txt') if r['service_id'] in on and kind[r['route_id']] in ('0', '800', '11')}
    nm = {r['stop_id']: r['stop_name'].replace('\xa0', ' ') for r in T('stops.txt')}
    S = collections.defaultdict(list)
    for r in T('stop_times.txt'):
        if r['trip_id'] in tr: S[r['trip_id']].append((int(r['stop_sequence']), nm[r['stop_id']], mins(r['departure_time']), mins(r['arrival_time'])))
    out = collections.defaultdict(list)
    for k, v in S.items():
        v.sort(); out[tr[k]].append(dict(id=k, stops=[(n, m) for _, n, m, _ in v], arr=v[-1][3]))
    return out

def dedup(seq):
    o = []
    for x in seq:
        if not o or o[-1] != x: o.append(x)
    return o

def jobs():
    """(card id, Simutrans line, line, from, to, every, real, first, last, alias)"""
    out = []
    S = load('brno', 'states', TRAM_STATE + '.json'); TT = load('brno', 'data', 'derived', TRAM_STATE, 'timetable.json')
    for sl in S['simutrans_lines']:
        sc = next(x for x in TT['schedule'] if x['id'] == sl['id'])
        for (l, o, d), r in zip(sl['entries'], sc['rows']):
            f = TT['fits']['|'.join([l, o, d])]
            out.append((f'line-{l}', sl['id'], l, o, d, r['every'], r['real'], f['first'], f['last'], S.get('stop_alias', {}).get(l, {})))
    S = load('brno-trolleybus', 'states', STATE + '.json'); TB = load('brno-trolleybus', 'data', 'derived', STATE, 'timetable.json')
    for sl in S['simutrans_lines']:
        sc = next(x for x in TB['schedule'] if x['id'] == sl['id'])
        for r in sc['rows']:
            a, b = r['span'].split('–')
            cid = 'line-' + {'33X': '33'}.get(sl['id'], sl['id']).replace('+', '-')      # 33X is typed on card 33
            out.append((cid, sl['id'], r['line'], r['stop'], r['to'], r['every'], r['real'], mins(a), mins(b), {}))
    return out

def main():
    F = feed(); out = collections.OrderedDict(); bad = []
    for cid, sim, line, o, d, every, real, first, last, al in jobs():
        n = lambda x: al.get(x, x)
        P = [t for t in F[line] if (n(t['stops'][0][0]), n(t['stops'][-1][0])) == (o, d)]
        hits = [t for t in P if t['stops'][0][1] % every in real and first <= t['stops'][0][1] <= last]
        if not hits: bad.append((cid, line, o, d)); continue
        seq = lambda t: tuple(dedup([x for x, _ in t['stops']]))
        c = collections.Counter(seq(t) for t in hits)
        best = max(c, key=lambda s: (c[s], -min(abs(t['stops'][0][1] - 960) for t in hits if seq(t) == s)))
        times = [hm(t['stops'][0][1]) for t in sorted(hits, key=lambda t: t['stops'][0][1]) if seq(t) == best and 900 <= t['stops'][0][1] < 1080]
        other = collections.defaultdict(list)
        for t in sorted(P, key=lambda t: t['stops'][0][1]):
            if seq(t) != best and 900 <= t['stops'][0][1] < 1080: other[seq(t)].append(hm(t['stops'][0][1]))
        oth = [dict(times=v, without=[x for x in best if x not in s], also=[x for x in s if x not in best]) for s, v in other.items()]
        out.setdefault(cid, []).append(dict(sim=sim, line=line, fr=o, to=d, stops=list(best), times=times, other=oth, src=SRC))
    if bad: sys.exit('rows with no trip at their own minutes: %s' % bad)
    for cid, legs in out.items():             # entries per Simutrans line, both ways (a loop's stop is typed once per pass)
        by = collections.defaultdict(int)
        for g in legs: by[g['sim']] += len(g['stops']) - 1
        for k, v in by.items(): assert v < 256, (cid, k, v)
    json.dump(out, open(os.path.join(HERE, 'data', 'brno-koleje_stops.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('stops for', len(out), 'cards,', sum(len(v) for v in out.values()), 'rows -> data/brno-koleje_stops.json')
    for cid, legs in out.items():
        print(' ', cid, '; '.join(f"{g['sim']} {g['fr']}→{g['to']} {len(g['stops'])} stops ({len(g['times'])} trips{', ' + str(len(g['other'])) + ' other' if g['other'] else ''})" for g in legs))

if __name__ == '__main__': main()

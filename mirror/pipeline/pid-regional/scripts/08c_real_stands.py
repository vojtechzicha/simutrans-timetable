"""The real stands at the hubs (owner, 4 Dec 2026: "some of these may have PID map / IDOS stands. Than we don't invent, but
present the actual stand numbers and layout where possible").

For every hub of data/derived/transfer_plan_2026-12-03/hubs.json: the PID stands (GTFS stops of that name, their platform
codes and coordinates), each with the bus lines that use it 13:00-19:00 on the service day, how many buses stand there at once,
and where it lies (compass side and distance from the middle of the stop). Lines are written from the cards where a card line
leaves or ends there ("406 → Praha :00"), else as "LINE → town". Each card line at a hub gets its stand in the Stand column
(the PID stand its trips that way use most). Writes lines.json `stations` (the hubs; earlier generated stops are replaced) and
lines' `stands`. usage: python 08c_real_stands.py [--dry]"""
import collections, csv, io, json, math, os, re, sys, zipfile
from common import HOME

D = os.path.join(HOME, 'data', 'derived', 'transfer_plan_2026-12-03')
HUBS = json.load(open(os.path.join(D, 'hubs.json'), encoding='utf-8'))['hubs']
SH = json.load(open(os.path.join(HOME, 'config.json'), encoding='utf-8')); OB = [o['id'] for o in SH['oblasti']]
H = {o: json.load(open(os.path.join(HOME, 'oblasti', o, 'lines.json'), encoding='utf-8')) for o in OB}
S = {o: json.load(open(os.path.join(HOME, 'oblasti', o, 'data', 'derived', 'schedule.json'), encoding='utf-8')) for o in OB}
C = {o: json.load(open(os.path.join(HOME, 'oblasti', o, 'data', 'derived', 'line_class.json'), encoding='utf-8')) for o in OB}
TR = {}
for o in OB:
    for L, tr in json.load(open(os.path.join(HOME, 'oblasti', o, 'data', 'derived', 'trips.json'), encoding='utf-8')).items():
        for t in tr: TR[t['tid']] = (o, L, t)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
def tm(s): h, m = s.split(':')[:2]; return int(h) * 60 + int(m)
town = lambda n: n.split(',')[0].strip()
def same(a, b):
    ta, tb = re.findall(r'\w+\.?', a.lower()), re.findall(r'\w+\.?', b.lower())
    return len(ta) == len(tb) and all(x == y or (x.endswith('.') and y.rstrip('.').startswith(x[:-1])) or (y.endswith('.') and x.rstrip('.').startswith(y[:-1])) for x, y in zip(ta, tb))

z = zipfile.ZipFile(os.path.join(HOME, SH['gtfs']['zip'])); rd = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8-sig'))
SD = SH['gtfs']['service_date']
cal = {r['service_id']: r for r in rd('calendar.txt')}; cd = collections.defaultdict(dict)
for r in rd('calendar_dates.txt'): cd[r['service_id']][r['date']] = r['exception_type']
import datetime
WD = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday'][datetime.date(int(SD[:4]), int(SD[4:6]), int(SD[6:])).weekday()]
def act(s):
    e = cd[s].get(SD)
    if e: return e == '1'
    c = cal.get(s); return bool(c) and c['start_date'] <= SD <= c['end_date'] and c[WD] == '1'
routes = {r['route_id']: r for r in rd('routes.txt')}
stops = {r['stop_id']: r for r in rd('stops.txt')}
hub_ids = {sid: s['stop_name'] for sid, s in stops.items() if s['stop_name'] in HUBS and s.get('location_type', '0') in ('', '0')}
trips = {t['trip_id']: t for t in rd('trips.txt') if act(t['service_id']) and routes[t['route_id']]['route_type'] == '3'}
seq = collections.defaultdict(list)
for r in rd('stop_times.txt'):
    if r['trip_id'] in trips: seq[r['trip_id']].append((int(r['stop_sequence']), r['stop_id'], r['arrival_time'], r['departure_time']))
calls = collections.defaultdict(list)          # hub -> calls
for tid, sq in seq.items():
    sq.sort()
    for i, (q, sid, a, d) in enumerate(sq):
        if sid in hub_ids and '13:00' <= d[:5] <= '19:00':
            calls[hub_ids[sid]].append(dict(tid=tid, sid=sid, code=stops[sid].get('platform_code') or '–', line=routes[trips[tid]['route_id']]['route_short_name'],
                                            head=trips[tid].get('trip_headsign', ''), arr=tm(a), dep=tm(d),
                                            kind='ends' if i == len(sq) - 1 else 'starts' if i == 0 else 'through'))

def card_of(c):
    """(oblast, key) of the call's trip on a sheet, if any"""
    x = TR.get(c['tid']); return (x[0], x[1]) if x and x[1] in H[x[0]]['lines'] else None
def legs_at(o, k, stop):
    ts = H[o]['lines'][k].get('timed_stops', [])
    for s in S[o].get(k, {}).get('sim', []):
        P = s['every']
        for g in s['legs']:
            if g['untimed']: continue
            if g['fr'] == stop: yield s, g, 'dep', sorted({r % P for r in g['real']}), P
            elif g['to'] == stop: yield s, g, 'arr', [], P
            else:
                for kk in g.get('knots', []):
                    if kk['stop'] == stop and stop in ts: yield s, g, 'dep', sorted({(r + kk['rt']) % P for r in g['real']}), P
def minutes(ms, P):
    if 60 % P == 0: return '/'.join(':%02d' % (m % 60) for m in sorted({m % 60 for m in ms}))
    return ', '.join(hm(t) for m in ms for t in sorted(x % 1440 for x in range(m, m + 1440, P)) if 720 <= t < 1200)
def compass(lat0, lon0, lat, lon):
    dy = (lat - lat0) * 111320; dx = (lon - lon0) * 111320 * math.cos(math.radians(lat0)); d = math.hypot(dx, dy)
    if d < 8: return 'in the middle'
    b = (math.degrees(math.atan2(dx, dy)) + 360) % 360
    return f"{round(d / 5) * 5} m {['north', 'north-east', 'east', 'south-east', 'south', 'south-west', 'west', 'north-west'][int((b + 22.5) // 45) % 8]}"
def ckey(c): return (0, int(c)) if c.isdigit() else (1, c)

# Ostředek and Divišov: the owner's own marks, tried in the game (4 Dec 2026), kept as lines.json has them (hand-set entries)
HAND = {'Ostředek', 'Divišov,nám.'}
new_st = collections.defaultdict(list); marks = collections.defaultdict(lambda: collections.defaultdict(dict)); stats = collections.Counter()
for hub in HUBS:
    cs = calls.get(hub, [])
    # the sheet name of the hub: from any call's trip on a sheet
    nm = collections.Counter()
    for c in cs:
        x = TR.get(c['tid'])
        if x:
            for s_, t_ in zip(x[2]['stops'], x[2]['times']):
                if t_ == c['dep']: nm[s_] += 1; break
    stop = nm.most_common(1)[0][0] if nm else hub
    ids = [sid for sid, n in hub_ids.items() if n == hub]
    lat0 = sum(float(stops[s]['stop_lat']) for s in ids) / len(ids); lon0 = sum(float(stops[s]['stop_lon']) for s in ids) / len(ids)
    pos = {}
    for sid in ids:
        pos.setdefault(stops[sid].get('platform_code') or '–', []).append((float(stops[sid]['stop_lat']), float(stops[sid]['stop_lon'])))
    sheets = set(); rows = []
    if hub in HAND: continue
    single = len({c['code'] for c in cs}) == 1
    for code in sorted({c['code'] for c in cs}, key=ckey):
        here = [c for c in cs if c['code'] == code]
        # owner, 4 Dec 2026: a stand bay holds one bus ("how can ostředek use 1 stand with multiple buses? That's why we had A1,
        # A2"): a PID stand where buses stand at once is a row of bays, one per bus; lines that never meet share one. 1 = the bay
        # reached last, for the bus that comes in first (the line whose arrival is earliest in the hour)
        grp = collections.defaultdict(list)
        for c in here: grp[(c['line'], town(c['head']) if c['kind'] != 'ends' else '', c['kind'] == 'ends')].append(c)
        order = sorted(grp, key=lambda g_: collections.Counter(c['arr'] % 60 for c in grp[g_]).most_common(1)[0][0])
        bays = []                                        # list of lists of groups
        for g_ in order:
            iv = [(c['arr'], max(c['dep'], c['arr'] + 1)) for c in grp[g_]]
            for b in bays:
                if all(b1 <= a2 or b2 <= a1 for (a1, b1) in iv for g2 in b for (a2, b2) in [(c['arr'], max(c['dep'], c['arr'] + 1)) for c in grp[g2]]):
                    b.append(g_); break
            else: bays.append([g_])
        base = code if code != '–' else 'A'
        def bay_label(i, n_=len(bays)):
            if n_ == 1: return base
            return f"{base}{i + 1}" if not base[-1].isdigit() else f"{base}{'abcdefghij'[i]}"
        BAY = {g_: bay_label(i) for i, b in enumerate(bays) for g_ in b}
        # buses at once: each bus stands from arrival to departure (at least a minute)
        ev = sorted([(c['arr'], 1) for c in here] + [(max(c['dep'], c['arr'] + 1), -1) for c in here])
        cur = mx = 0
        for _, d_ in ev: cur += d_; mx = max(mx, cur)
        texts = []; dests = collections.Counter()
        per_bay = collections.defaultdict(list)
        for c in here:
            dest = town(c['head']) if c['kind'] != 'ends' else ''
            bl = BAY[(c['line'], dest, c['kind'] == 'ends')]
            if dest: dests[dest] += 1
            cl = card_of(c); txt = None
            if cl:
                o, k = cl; sheets.add(o); lab = C[o][k].get('label', k)
                for s_, g, kd, ms, P in legs_at(o, k, stop):
                    if c['kind'] == 'ends' and kd == 'arr':
                        txt = f"{lab} ends here"; marks[o][k].setdefault(stop, {})['arrive'] = f"arrives at {stop}, stand {bl}"; break
                    if c['kind'] != 'ends' and kd == 'dep' and (same(town(g['to']), dest) or any(same(town(y), dest) for y in g['stops'][g['stops'].index(stop) + 1:] if stop in g['stops'])):
                        name = s_['name'] if s_['name'] != lab else lab
                        txt = f"{name} → {g['to'].split(', ')[0] if town(g['to']) != town(stop) else g['to']} {minutes(ms, P)}".strip()
                        marks[o][k].setdefault(stop, {}).setdefault(g['to'], collections.Counter())[bl] += 1; break
            if not txt: txt = f"{c['line']} ends here" if c['kind'] == 'ends' else f"{c['line']} → {dest}"
            if txt not in per_bay[bl]: per_bay[bl].append(txt)
        p = pos.get(code, [(lat0, lon0)]); la = sum(x for x, _ in p) / len(p); lo = sum(y for _, y in p) / len(p)
        where = compass(lat0, lon0, la, lo)
        direction = 'towards ' + ' and '.join(t for t, _ in dests.most_common(2)) if dests else 'arrivals'
        what = ('one PID stand (a turning point): one row of bays' if single else f"PID stand {code}") + f" · {where}"
        rows.append(dict(direction=direction, stands=[dict(stand=bay_label(i), note=what if i == 0 else '', lines=sorted(per_bay[bay_label(i)], key=lambda s: (re.sub(r'\D.*', '', s).zfill(4), s))) for i in range(len(bays))]))
        stats['PID stands'] += 1; stats['bays'] += len(bays)
    entry = dict(name=stop, rows=rows, note='', pid=hub, real=True)
    for o in sheets: new_st[o].append(entry)
print(dict(stats), {o: len(v) for o, v in new_st.items()})
if '--dry' not in sys.argv:
    for o in OB:
        h = H[o]; hubnames = {e['name'] for v in new_st.values() for e in v}
        h['stations'] = [e for e in h.get('stations', []) if e.get('hand')] + sorted(new_st.get(o, []), key=lambda e: e['name'])
        for k, x in h['lines'].items():
            handnames = {e['name'] for e in h.get('stations', []) if e.get('hand')}
            for s_ in list(x.get('stands', {})):
                if s_ not in handnames: x['stands'].pop(s_)
            if 'stands' in x and not x['stands']: x.pop('stands')
        for k, mk in marks.get(o, {}).items():
            cur = h['lines'][k].setdefault('stands', {})
            for stop, m in mk.items():
                cur[stop] = {to: (v if isinstance(v, str) else v.most_common(1)[0][0]) for to, v in m.items()}
        json.dump(h, open(os.path.join(HOME, 'oblasti', o, 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

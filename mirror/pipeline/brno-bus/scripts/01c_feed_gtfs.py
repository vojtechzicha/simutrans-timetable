"""The trips of Tue 15 Dec 2026 from the IDS JMK data of 18 Dec 2026, as a small GTFS for 03_timetable.py (added 18 Dec 2026, state 2026-12-15).

  python3 01c_feed_gtfs.py --state 2026-12-15

The IDS JMK data of 18 Dec (brno/data/raw/gtfs/2026-12-18) has stop_times but no trips.txt: api.txt names each trip "line/trip number".
It holds every trip twice or more, once per calendar; the term-time workday copy is trip_id 36000-41999 (the same group the trams and
trolleybuses page takes as 15 Dec). In it, DPMB's workday trips are numbers 100-399 and 1000-3999 (weekend 4000s, school-holiday
workdays 5000s, as the JDF fixed codes of 10 Dec show). The group is identical, trip by trip, to DPMB's CIS JŘ version of 10 Dec on every
line except 41, 62 and 63 (moved or gone from 13 Dec), and holds every trip of BDS-BUS 48 and 74's version of 13 Dec: so it is the 15 Dec
timetable the export does not yet have. Lines with no trips in the group are read from the CIS JŘ export (jdf.py) on the state's day:
73 (ČSAD Ústí nad Orlicí, BORS) on 15 Dec, 211 on 10 Dec (its DPMB trips, numbered 1-99, are the feed's, trip by trip). The bus trips of
trolleybus line 33 (licence 738033, Hlavní nádraží -> Slatina, sídliště) are taken by their JDF numbers.
State "feed": {"gtfs": "2026-12-18", "tid": [36000, 42000], "lines": [...], "jdf_lines": {line: day}, "by_number": {line: licence}}.
Writes data/raw/gtfs/<state gtfs_date>/gtfs.zip and data/derived/<state>/feed_vs_jdf.json (per line: trips the same as the JDF, moved, only on one side).
"""
import argparse, collections, csv, datetime as dt, io, json, os, re, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jdf
from common import RAW, DER, TRAM, state, save

p = argparse.ArgumentParser(); p.add_argument('--state', required=True); a = p.parse_args()
S = state(a.state); FD = S['feed']; J = S['jdf']
mins = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
f = lambda m: '%d:%02d:00' % (m // 60, m % 60)
wk = lambda n: 100 <= n < 400 or 1000 <= n < 4000
LINES = set(FD['lines'])
V = jdf.versions(set(J['lics']), J['export'])
D = dt.date.fromisoformat(J['day']); FB = dt.date.fromisoformat(J['fallback_day'])
def jdf_day(lic):
    vs = [x for x in V if x['lic'] == lic]; v = jdf.pick(vs, D)
    return (v, D) if v else (jdf.pick(vs, FB), FB)
PUB = collections.defaultdict(list)                      # public line -> licences
for v in V: PUB[v['pub']].append(v['lic'])
for k in PUB: PUB[k] = sorted(set(PUB[k]))
ALIAS = {str(int(l[3:])): v['pub'] for v in V for l in [v['lic']] if l.startswith('738') and v['pub'] != str(int(l[3:]))}   # 790 -> E50 ...

# ---- the feed's group
z = zipfile.ZipFile(os.path.join(TRAM, 'data', 'raw', 'gtfs', FD['gtfs'], 'gtfs.zip')); rd = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8-sig'))
api = {}
for ln in io.TextIOWrapper(z.open('api.txt'), encoding='utf-8-sig'):
    m = re.match(r'Linka/CVlaku = trip_id: (\S+)/(\d+) = (\d+)', ln.strip())
    if m: api[m.group(3)] = (ALIAS.get(m.group(1), m.group(1)), int(m.group(2)))
names = {r['stop_id']: r['stop_name'].replace('\xa0', ' ') for r in rd('stops.txt')}
NUM = {}                                                 # line -> trip numbers taken by number, whatever their group: {line: {licence: [numbers] | "all"}}
for line, spec in FD.get('by_number', {}).items():
    NUM[line] = set()
    for lic, ns in spec.items():
        v, d = jdf_day(lic)
        NUM[line] |= {t['sp'] for t in jdf.trips(v, d) if ns == 'all' or t['sp'] in ns}
        PUB.setdefault(line, []); PUB[line] = sorted(set(PUB[line]) | {lic})
lo, hi = FD['tid']
OTHER = collections.defaultdict(set)                     # trip numbers of the other operators' licences of a DPMB line (41 DOPAZ, 47, 74)
for line in LINES:
    for lic in PUB.get(line, []):
        if not lic.startswith('738'):
            v, d = jdf_day(lic)
            if v: OTHER[line] |= {t['sp'] for t in jdf.trips(v, d)}
ALL = collections.defaultdict(list)                     # every copy of every trip of the lines, by (line, number, trip_id)
for r in rd('stop_times.txt'):
    k = api.get(r['trip_id'])
    if not k or k[0] not in LINES or k[0] in FD['jdf_lines']: continue
    ALL[(k[0], k[1], int(r['trip_id']))].append((int(r['stop_sequence']), names[r['stop_id']], mins(r['arrival_time']), mins(r['departure_time'])))
def take(line, n):
    if line in NUM: return n in NUM[line]
    return not any(l.startswith('738') for l in PUB.get(line, [])) or wk(n) or n in OTHER.get(line, set())
trips = []                                               # (line, number, licence, [(stop, arr, dep)])
seen = set()
for (line, n, tid), v in sorted(ALL.items()):
    if (line, n) in seen or not (lo <= tid < hi) or not take(line, n): continue    # the term-time copy, one per trip number
    seen.add((line, n)); v.sort(); trips.append([line, n, None, [(x[1], x[2], x[3]) for x in v]])
for line, ns in NUM.items():                             # by number: the term-time copy where there is one, else the first copy
    for n in sorted(ns):
        if (line, n) in seen: continue
        cp = sorted(t for (l_, n_, t) in ALL if l_ == line and n_ == n)
        if not cp: print('  not in the data:', line, n); continue
        tid = next((t for t in cp if lo <= t < hi), cp[0]); v = sorted(ALL[(line, n, tid)]); seen.add((line, n))
        trips.append([line, n, None, [(x[1], x[2], x[3]) for x in v]])
# a trip the JDF runs on a workday that the term-time group lacks (it runs on other days too, so the data keeps it in another calendar's
# group): its copy from that group, where the data has the number at all (no copy: the trip is gone, as all of 62)
JWD = {}
for line in LINES - set(FD['jdf_lines']) - set(NUM):
    for lic in PUB.get(line, []):
        v, d = jdf_day(lic)
        if v: JWD[(line, lic)] = {t['sp'] for t in jdf.trips(v, d) if take(line, t['sp'])}
extra = collections.Counter()
for (line, lic), nums in JWD.items():
    for n in sorted(nums):
        if (line, n) in seen: continue
        cp = sorted(t for (l_, n_, t) in ALL if l_ == line and n_ == n)
        if not cp: continue
        v = sorted(ALL[(line, n, cp[0])]); seen.add((line, n)); extra[line] += 1
        trips.append([line, n, None, [(x[1], x[2], x[3]) for x in v]])
# licence of each trip: the JDF trip of the same number among the line's licences, else the line's DPMB licence
JT = {}
for line in LINES:
    for lic in PUB.get(line, []):
        v, d = jdf_day(lic)
        if v: JT[lic] = {t['sp']: t for t in jdf.trips(v, d)}
for t in trips:
    cand = [l for l in PUB.get(t[0], []) if t[1] in JT.get(l, {})]
    t[2] = (cand[0] if len(cand) == 1 else next((l for l in cand if l.startswith('738')), cand[0] if cand else next((l for l in PUB.get(t[0], []) if l.startswith('738')), 'feed')))
# lines read from the export
for line, day in FD['jdf_lines'].items():
    for lic in PUB.get(line, []):
        vs = [x for x in V if x['lic'] == lic]; v = jdf.pick(vs, dt.date.fromisoformat(day))
        if not v: continue
        for t in jdf.trips(v, dt.date.fromisoformat(day)):
            trips.append([line, t['sp'], lic, list(zip(t['stops'], t['arrs'], t['deps'])), True])
# JDF stop names -> IDS JMK names, by position against the feed trips of the same number (the same trips)
votes = collections.defaultdict(collections.Counter)
for t in trips:
    if len(t) > 4: continue
    jt = JT.get(t[2], {}).get(t[1])
    if jt and len(jt['stops']) == len(t[3]):
        for x, y in zip(jt['stops'], t[3]): votes[x][y[0]] += 1
JN = {k: c.most_common(1)[0][0] for k, c in votes.items()}
guessed = set()
for t in trips:
    if len(t) > 4:
        out = []
        for z_, ar, de in t[3]:
            n = JN.get(z_)
            if not n: n = jdf.guess_name(z_); guessed.add((z_, n))
            out.append((n, ar, de))
        t[3] = out

# ---- write
rows = dict(routes=[], trips=[], stop_times=[]); used = set()
for line in sorted({t[0] for t in trips}): rows['routes'].append(['L' + line, '1', line, line, '3'])
for t in trips:
    tid = f'{t[0]}/{t[1]}'; rows['trips'].append(['L' + t[0], 'D', tid, t[3][-1][0], t[2]])
    for i, (n, ar, de) in enumerate(t[3]):
        rows['stop_times'].append([tid, f(ar), f(de), n, str(i + 1)]); used.add(n)
def csvs(hd, rs):
    b = io.StringIO(); w = csv.writer(b, lineterminator='\n'); w.writerow(hd); w.writerows(rs); return b.getvalue()
sd = S['service_date']; buf = io.BytesIO()
with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as zo:
    for n, hd, rs in (('routes.txt', ['route_id', 'agency_id', 'route_short_name', 'route_long_name', 'route_type'], rows['routes']),
                      ('trips.txt', ['route_id', 'service_id', 'trip_id', 'trip_headsign', 'licence'], rows['trips']),
                      ('stop_times.txt', ['trip_id', 'arrival_time', 'departure_time', 'stop_id', 'stop_sequence'], rows['stop_times']),
                      ('stops.txt', ['stop_id', 'stop_name'], [[n, n] for n in sorted(used)]),
                      ('calendar.txt', ['service_id', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday', 'start_date', 'end_date'], [['D', '0', '0', '0', '0', '0', '0', '0', sd, sd]]),
                      ('calendar_dates.txt', ['service_id', 'date', 'exception_type'], [['D', sd, '1']])):
        zi = zipfile.ZipInfo(n, (2026, 12, 18, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED; zo.writestr(zi, csvs(hd, rs))
dest = os.path.join(RAW, 'gtfs', S['gtfs_date'], 'gtfs.zip'); os.makedirs(os.path.dirname(dest), exist_ok=True)
open(dest, 'wb').write(buf.getvalue())

# ---- the feed against the JDF, per line (trip number, stops and times)
cmp = {}
for line in sorted(LINES - set(FD['jdf_lines'])):
    a_ = {t[1]: [len(t[3]), t[3][0][2], t[3][-1][1]] for t in trips if t[0] == line}      # stops counted, not named: some names differ in form
    b_ = {}
    for lic in PUB.get(line, []):
        for n, jt in JT.get(lic, {}).items():
            if line in NUM and n not in NUM[line]: continue
            if lic.startswith('738') and not wk(n) and line not in NUM: continue
            b_[n] = [len(jt['stops']), jt['deps'][0], jt['arrs'][-1]]
    same = sum(1 for n in a_ if b_.get(n) == a_[n]); moved = sorted(n for n in a_ if n in b_ and b_[n] != a_[n])
    pm = lambda n, src: 780 <= src[n][-2] < 1140
    cmp[line] = dict(feed=len(a_), jdf=len(b_), same=same, moved=len(moved), moved_pm=sum(1 for n in moved if pm(n, a_)),
                     only_feed=sorted(n for n in a_ if n not in b_), only_jdf=sorted(n for n in b_ if n not in a_),
                     only_jdf_pm=sum(1 for n in b_ if n not in a_ and pm(n, b_)))
save(dict(feed=FD['gtfs'], tid=FD['tid'], lines=cmp, guessed=sorted(guessed)), os.path.join(DER, S['name'], 'feed_vs_jdf.json'))
print('feed', dest, len(trips), 'trips (from other groups:', dict(extra), '); lines differing from the JDF:',
      {k: (v['moved'], v['moved_pm'], len(v['only_feed']), len(v['only_jdf'])) for k, v in cmp.items() if v['moved'] or v['only_feed'] or v['only_jdf']})

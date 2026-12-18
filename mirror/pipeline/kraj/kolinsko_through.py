"""Buses that run on as another line, for the pages Kolínsko, Kutnohorsko and Praha-východ (17 Dec 2026, second review):
python3 -I kraj/kolinsko_through.py  ->  kraj/data/{kolinsko,kutnohorsko,praha-vychod}_through.json

Two sources, both read-only:
- PID GTFS of 3 Dec 2026 (pid-regional/data/raw/gtfs/2026-12-03), service day Tue 15 Dec 2026, bus trips: block_id = the same bus runs on
  (only some operators fill it);
- the PID live poll of Tue 15 Dec 2026 (pid-regional/data/raw/live/2026-12-15: polls.jsonl = which trip each bus ran, vehicles.jsonl = its
  course). The poll of 16 Dec failed (network error, no polls.jsonl), so 15 Dec is the only poll day of the new timetable.
A pair = two consecutive trips of one bus (block or poll), line A then line B (A != B), A ends where B starts (the same GTFS stop name, or two stops
within 800 m, as Čáslav, aut.st. and žel.st.; east fix 18 Dec 2026: the stop is then written "<A's stop> → <B's stop>"),
B leaves 0-30 min after A arrives, between 12:00 and 20:00 (east review 18 Dec 2026: 12:30-19:30 left out returns at 12:04, 19:34, 19:35, 19:45), and A or B is a line of one of the three pages (route L<n> of a card l-<n>;
the Říčany town lines are the feed's "MHD n" routes that run in Říčany; the Kolín town lines are not in the PID feed).
Each page's file holds the pairs that touch its own lines, with every event (bus, course, A's arrival, B's departure), and where each line's
card is (repo data/kraje.json). kolinsko_check.py proves that the page's "Buses that run on as another line" names every pair seen twice or more.
`long` (east review, 18 Dec 2026): the same pairs with B leaving 31-60 min after A arrives (a bus that stands between the two lines, as 367 -> 346
at Černý Most, 36 min); kolinsko_check.py proves that every one seen twice or more is named too."""
import csv, io, json, os, re, sys, zipfile, collections
HERE = os.path.dirname(os.path.abspath(__file__))
PID = os.path.join(HERE, '..', 'pid-regional', 'data', 'raw')
REPO = os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-timetable')
DAY, LIVE = '20261215', os.path.join(PID, 'live', '2026-12-15')
LO, HI = 12 * 60, 20 * 60
hm = lambda x: f'{x // 60}:{x % 60:02d}'

K = json.load(open(os.path.join(REPO, 'data', 'kraje.json'), encoding='utf-8'))
where = collections.defaultdict(set)           # line number -> sheet ids whose cards carry l-<number>
for k in K['kraje']:
    for s in k['sheets']:
        for c in s.get('cards', []):     # PID regional cards l-<n>, Prague bus cards l<n>; ODIS sheets reuse the numbers, so they are left out
            m = re.fullmatch(r'l-?([A-Z]?\d{2,4})', c[1])
            if m and (c[0].startswith('pid-') or c[0] == 'prague-bus-lines-check'): where[m.group(1)].add(s['id'])
PAGES = ('kolinsko', 'kutnohorsko', 'praha-vychod')

Z = zipfile.ZipFile(os.path.join(PID, 'gtfs', '2026-12-03', 'gtfs.zip'))
R = lambda n: csv.DictReader(io.TextIOWrapper(Z.open(n), 'utf-8-sig'))
svc = set()
for c in R('calendar.txt'):
    if c['start_date'] <= DAY <= c['end_date'] and c['tuesday'] == '1': svc.add(c['service_id'])
for c in R('calendar_dates.txt'):
    if c['date'] == DAY: (svc.add if c['exception_type'] == '1' else svc.discard)(c['service_id'])
routes = {r['route_id']: r for r in R('routes.txt') if r['route_type'] == '3'}
stops = {s['stop_id']: s['stop_name'] for s in R('stops.txt')}
import math
LL = {s['stop_name']: (float(s['stop_lat'] or 0), float(s['stop_lon'] or 0)) for s in R('stops.txt')}   # one point per name is enough at 800 m
def dist(a, b):
    (y1, x1), (y2, x2) = LL[a], LL[b]
    return math.hypot((y1 - y2) * 111000, (x1 - x2) * 111000 * math.cos(math.radians(y1)))
T = {}
for t in R('trips.txt'):
    if t['service_id'] in svc and t['route_id'] in routes:
        T[t['trip_id']] = dict(r=routes[t['route_id']]['route_short_name'], b=t.get('block_id', ''), st=[])
def mins(x): h, mi, _ = map(int, x.split(':')); return h * 60 + mi
for s in R('stop_times.txt'):
    t = T.get(s['trip_id'])
    if t: t['st'].append((int(s['stop_sequence']), stops[s['stop_id']], mins(s['arrival_time']), mins(s['departure_time'])))
for t in T.values(): t['st'].sort()
T = {k: t for k, t in T.items() if t['st']}

# the Říčany town lines: "MHD n" routes with a stop in Říčany
for t in T.values():
    if t['r'].startswith('MHD ') and any(s[1].startswith('Říčany') for s in t['st']): t['r'] = 'Říčany ' + t['r']
mine = {}                                      # line label -> pages it is on (of the three)
for n, sh in where.items():
    p = sorted(sh & set(PAGES))
    if p: mine[n] = p
for n in ('Říčany MHD 1', 'Říčany MHD 2', 'Říčany MHD 3', 'Říčany MHD 7', 'Říčany MHD 9'): mine[n] = ['praha-vychod']
def home(n):
    return sorted(where.get(n, set())) or (['praha-vychod'] if n.startswith('Říčany MHD') else [])

pairs = collections.defaultdict(lambda: {'block': [], 'poll': []}); pairs_long = collections.defaultdict(lambda: {'block': [], 'poll': []})
def add(src, a, b, ev):
    A, B = T[a], T[b]
    if A['r'] == B['r'] or not ({A['r'], B['r']} & set(mine)): return
    ea, sb = A['st'][-1], B['st'][0]; gap = sb[3] - ea[2]
    if (ea[1] != sb[1] and dist(ea[1], sb[1]) > 800) or not (0 <= gap <= 60) or not (LO <= sb[3] <= HI): return
    st = ea[1] if ea[1] == sb[1] else f'{ea[1]} → {sb[1]}'
    (pairs if gap <= 30 else pairs_long)[(A['r'], B['r'], st)][src].append(dict(ev, arr=hm(ea[2]), dep=hm(sb[3]), a_from=A['st'][0][1], a_at=hm(A['st'][0][3]), b_to=B['st'][-1][1]))

blocks = collections.defaultdict(list)
for k, t in T.items():
    if t['b']: blocks[t['b']].append(k)
for bl, ks in blocks.items():
    ks.sort(key=lambda k: T[k]['st'][0][3])
    for a, b in zip(ks, ks[1:]): add('block', a, b, {'block': bl})

seen = collections.defaultdict(list); course = {}; vcourses = collections.defaultdict(set); op = {}
for l in open(os.path.join(LIVE, 'polls.jsonl'), encoding='utf-8'):
    try: r = json.loads(l)
    except ValueError: continue
    for x in r.get('buses', []): seen[x[0]].append((r['t'], x[2]))
for l in open(os.path.join(LIVE, 'vehicles.jsonl'), encoding='utf-8'):
    try: r = json.loads(l)
    except ValueError: continue
    c = (r.get('course') or '').split(' na ')[-1].strip()
    if c: course[(r['vehicle'], r['trip'])] = c; vcourses[r['vehicle']].add(c)
    if r.get('operator'): op[r['vehicle']] = r['operator']
for v, obs in seen.items():
    trs = list(dict.fromkeys(tr for _, tr in sorted(obs) if tr in T))
    trs.sort(key=lambda k: T[k]['st'][0][3])
    for a, b in zip(trs, trs[1:]):
        add('poll', a, b, {'bus': v, 'operator': op.get(v, ''), 'course_a': course.get((v, a), ''), 'course_b': course.get((v, b), ''),   # the poll names a course only now and then
                           'courses_day': sorted(vcourses.get(v, ()))})

def page_pairs(pg, pairs):
    out = []
    for (a, b, st), d in sorted(pairs.items()):
        if pg not in mine.get(a, []) + mine.get(b, []): continue
        for x in d.values(): x.sort(key=lambda e: e['dep'].zfill(5))
        out.append(dict(a=a, b=b, stop=st, a_on=home(a), b_on=home(b), n_block=len(d['block']), n_poll=len(d['poll']), **d))
    out.sort(key=lambda p: (-max(p['n_block'], p['n_poll']), p['a'], p['b']))
    return out
for pg in PAGES:
    out = page_pairs(pg, pairs); out_long = page_pairs(pg, pairs_long)
    f = os.path.join(HERE, 'data', f'{pg}_through.json')
    json.dump(dict(day='Tue 15 Dec 2026', window=[hm(LO), hm(HI)], sources=['PID GTFS 2026-12-03 block_id', 'PID live poll 2026-12-15'], pairs=out, long=out_long),
              open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(pg, len(out), 'pairs;', sum(1 for p in out if max(p['n_block'], p['n_poll']) >= 2), 'seen twice or more;', len(out_long), 'at 31-60 min,',
          sum(1 for p in out_long if max(p['n_block'], p['n_poll']) >= 2), 'seen twice or more')

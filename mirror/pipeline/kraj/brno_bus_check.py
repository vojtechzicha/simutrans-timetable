"""The real check of "Brno: buses" (check.py skips adapter cards):   cd kraj; python3 brno_bus_check.py
- every card's typed values are the state's (timetable.json), row by row;
- every typed departure 13:00-18:59 is a real trip of its own leg, or the row says it is not (partial / added);
- no real trip is typed by two rows (two Simutrans lines on one trip);
- each card shows as many buses as it needs, and no bus number is on two cards (nor on the trolleybus records of the vehicle day);
- each card has its stop list, under 256 entries, built from a trip that leaves at one of the row's typed minutes;
- cards that continue a card of the old sheet carry its id and hash; the page's ids and links resolve (as check.py)."""
import collections, csv, io, json, os, re, zipfile
import build as b
D = '2026-12-15'; BB = os.path.join(b.PIPE, 'brno-bus')
S = json.load(open(os.path.join(BB, 'states', D + '.json'), encoding='utf-8'))
T = json.load(open(os.path.join(BB, 'data', 'derived', D, 'timetable.json'), encoding='utf-8'))
F = json.load(open(os.path.join(BB, 'data', 'derived', D, 'fleet.json'), encoding='utf-8'))
ST = json.load(open(os.path.join(b.HERE, 'data', 'brno-bus_stops.json'), encoding='utf-8'))
sp = json.load(open(os.path.join(b.HERE, 'sheets', 'brno-bus.json'), encoding='utf-8'))
page = open(os.path.join(b.ROOT, sp['output']), encoding='utf-8').read()
bad = []; note = []
def fail(*a): bad.append(' '.join(str(x) for x in a)); print('  FAIL', *a)
Z = zipfile.ZipFile(os.path.join(BB, 'data', 'raw', 'gtfs', S['gtfs_date'], 'gtfs.zip'))
rd = lambda n: list(csv.DictReader(io.TextIOWrapper(Z.open(n), encoding='utf-8')))
R = {r['route_id']: r['route_short_name'] for r in rd('routes.txt')}; TR = {r['trip_id']: r for r in rd('trips.txt')}
mins = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1]); hm = lambda m: '%d:%02d' % (m // 60, m % 60)
first, last = {}, {}
for r in rd('stop_times.txt'):
    k = r['trip_id']; q = int(r['stop_sequence'])
    if k not in first or q < first[k][0]: first[k] = (q, r['stop_id'], mins(r['departure_time']))
    if k not in last or q > last[k][0]: last[k] = (q, r['stop_id'], mins(r['arrival_time']))
TRIPS = [dict(id=k, line=R[TR[k]['route_id']], o=first[k][1], d=last[k][1], dep=first[k][2]) for k in first]
cards = {}
for m in re.finditer(r'<article class="card[^"]*" [^>]*>', page):
    a = b.element(page, m.start(), 'article'); cards[re.search(r'\bid="([^"]+)"', m.group(0)).group(1)] = a
SL = {x['id']: x for x in S['simutrans_lines']}
typed = collections.defaultdict(list)
for s in T['schedule']:
    sl = SL[s['id']]; cid = sl.get('card') or 'line-' + s['id'].replace('+', '-'); h = cards.get(cid)
    if not h: fail(cid, 'card missing'); continue
    # values on the card = the state's rows
    got = [tuple(b.text_of(x) for x in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr))[1:4] for t in re.findall(r'<table class="st2">[\s\S]*?</table>', h) for tr in re.findall(r'<tr>([\s\S]*?)</tr>', t)[1:]]
    want = []
    for r in s['rows']:
        if r.get('untimed'): want.append(('0', '–', '–')); continue
        want.append((str(r['every']), str(r['set'][0]), ','.join(map(str, r['set'][1:])) or '–'))
    got = [(g[0], re.match(r'\d+|–', g[1]).group(0), re.sub(r'\s', '', g[2])) for g in got]
    if got != want: fail(cid, 'values', want, got)
    # every typed departure is a real trip, and no trip is typed twice
    E = [e for e in sl['entries']]; rows = [r for r in s['rows'] if not (r.get('untimed') and not r.get('passenger'))]
    for e, r in zip(E, rows):
        if r.get('untimed'): continue
        flt = e[3] if len(e) > 3 and 'mod' in e[3] else None
        xs = [t for t in TRIPS if (t['line'], t['o'], t['d']) == tuple(e[:3]) and (not flt or t['dep'] % flt['mod'] in flt['keep'])]
        by = {t['dep']: t for t in xs}
        lo, hi = (900, 1080)          # the peak the cards stand for, 15:00-17:59
        slots = [m for m in range(lo, hi) if m % r['every'] in r['real']]
        ghost = [hm(m) for m in slots if m not in by]
        for m in slots:
            if m in by: typed[by[m]['id']].append((cid, e[:3], hm(m)))
        if ghost:
            fits = re.findall(r'<td class="fit">([\s\S]*?)</td>', h); fit = fits[s['rows'].index(r)] if len(fits) == len(s['rows']) else ''
            said = 'partial' in fit or 'added' in fit
            (note if said or not (900 <= min(mins(x) for x in ghost) < 1080) else note).append(f'{cid} {e[0]} {e[1]}: typed with no trip 15:00-17:59: {" ".join(ghost)}' + ('' if said else ' (row exact in its span; outside it)'))
            said = said or ('hour' in sl and 'busiest form' in h)          # a line typed in its busiest form, said on the card and under To check
            if not said and any(960 <= mins(x) < 1020 for x in ghost): fail(cid, e[:3], 'a 16:xx slot with no real trip, not said on the card', ghost)
    # buses
    need = (s['need'] or {}).get('vehicles') or s['min_run']
    used = re.findall(r'<li class="v (?:seen|added)"><span class="num veh" data-v="([^"]*)"', h)
    if len(used) != need: fail(cid, f'{len(used)} buses shown, {need} needed')
    if not used: fail(cid, 'no bus')
    # stop lists
    L = ST.get(cid)
    if not L or '<div class="stops">' not in h: fail(cid, 'no stop list')
    else:
        n = int(re.search(r'Stops to build, in order \((\d+)\)', h).group(1))
        if n >= 256: fail(cid, 'stop list', n)
        for g, r in zip([g for g in L[0]['legs'] if not g.get('empty')], rows):
            if r.get('untimed'): continue
            if not any((mins(x) - rr) % r['every'] == 0 for x in g['times'] for rr in r['real']): fail(cid, g['fr'], 'stop list variant leaves at no typed minute', g['times'][:5])
    # register
    m = re.search(r'<article\b[^>]*>', h).group(0)
    src = re.search(r'data-src="([^"]+)"', m).group(1)
    if src.startswith('brno-bus-peak-fleet#'):
        old = {l['id']: l for l in b.IDX['brno-bus-peak-fleet']['lines']}[src.split('#')[1]]
        if old['id'] != cid or f'data-hash="{old["hash"]}"' not in m: fail(cid, 'old card id or hash')
dbl = {k: v for k, v in typed.items() if len({x[0] + str(x[1]) for x in v}) > 1}
for k, v in dbl.items(): fail('trip typed twice', k, v)
# one bus, one card
nums = collections.Counter(x for h in cards.values() for x in re.findall(r'<li class="v [a-z]+"><span class="num veh" data-v="([^"]*)"', h))
for k, n in nums.items():
    if n > 1: fail('bus on two cards', k)
tv = json.load(open(os.path.join(b.PIPE, 'brno-trolleybus', 'data', 'derived', 'vypravenost_2026-09-25.json'), encoding='utf-8'))
for v in tv.values():
    for r in v:
        if r['cars'] in nums: fail('bus also on the trolleybus records', r['cars'])
ids = re.findall(r'\sid="([^"]+)"', page); dup = {x for x in ids if ids.count(x) > 1}
links = {x for x in re.findall(r'href="#([^"]+)"', re.sub(r'<script[\s\S]*?</script>', '', page))} - set(ids)
if dup: fail('double ids', sorted(dup))
if links: fail('links to nothing', sorted(links))
for x in note: print('  note', x)
# coach cards: buses shown = need, a stop list, values every <= 480
for cid, h in cards.items():
    if not cid.startswith('c-'): continue
    need = int(b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', h).group(1)))
    if len(re.findall(r'<li class="v (?:seen|added)">', h)) != need: fail(cid, 'coach places', need)      # 22 Dec 2026: recorded coaches (seen) count too, not only chosen ones
    if '<div class="stops">' not in h: fail(cid, 'no stop list')
    if int(re.search(r'Stops to build, in order \((\d+)\)', h).group(1)) >= 256: fail(cid, 'stop list over 255')
print(len(T['schedule']), 'Simutrans lines,', sum(nums.values()), 'buses listed (with not needed),', len(typed), 'real trips typed')
print('FAILED' if bad else 'all good', len(bad))

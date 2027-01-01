"""Stops to build for every card of "Praha: trams, trolleybuses, metro, ferries" -> data/praha-koleje_stops.json
{card id: [{sim, line, fr, to, stops, times, other, src}]}

python3 -I -B kraj/praha_koleje_stops.py          (reads PID GTFS exports: run isolated)

Each card keeps the timetable of its own state, so its stops come from that state's export:
- trams: the tram sheet's state 2026-12-22 (the closure ended). Its timetable.json says per line which export and day the card's rows
  come from ("src"): 7, 9, 10, 11 and 16 from the export of 18 Dec (Tue 22 Dec 2026), every other line kept from state 2026-10-12
  (export of 13 Oct, Tue 20 Oct 2026); 35 from the export of 18 Dec (the same trips in January 2027); the replacement bus X25: the export of 18 Dec, Tue 22 Dec;
- trolleybuses 51 and 53: the trolleybus state 2026-12-13 (export of 2 Dec, Tue 15 Dec 2026);
- trolleybuses 52, 58 and 59: the same state, which keeps them on the export of 28 Sep (Tue 29 Sep 2026; same trips on 15 Dec).
A row's variant is the one its own typed minutes run: the trips of the row's ends (the pipeline's stop aliases applied to the ends
only) that leave at the row's real minutes inside its fit window (timetable.json real / every / first / last). The commonest stop
list among them is the variant; every other list of those ends in 15:00-17:59 is named with its times. The listed stops are the
feed's own names, so an alias never hides a stop (Kobylisy before Březiněveská, Letiště before Terminál 1).
Consecutive stops of one name (the arrival and departure platforms of a loop) are typed once.

Also prints, for the coordinator (nothing is written for them): how the tram rows' real minutes look on Tue 15 Dec in the export of
3 Dec, and the trips that one block_id runs across two line numbers at the tram and trolleybus termini (through / switching
vehicles), from the same export."""
import collections, csv, io, json, os, re, sys, zipfile, datetime as dt, html as H
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); ROOT = os.path.dirname(PIPE)
REPO = os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-timetable')
# the source sheets left the site index (retired): read from the working folder
FILE = lambda slug: os.path.join(ROOT, {'prague-tram-peak-fleet': 'Prague Tram Peak Fleet.html', 'prague-trolleybus-peak-fleet': 'Prague Trolleybus Peak Fleet.html'}[slug])
hm = lambda m: '%d:%02d' % (m // 60, m % 60)

def text_of(h):
    h = re.sub(r'<(script|style)\b[\s\S]*?</\1>', ' ', h)
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def article(slug, cid):
    s = open(FILE(slug), encoding='utf-8').read()
    m = re.search(rf'<article\b[^>]*\bid="{re.escape(cid)}"[^>]*>', s)
    return s[m.start():s.index('</article>', m.start())]

def card_rows(h, label):
    """[(sim, line, o, d)] in card order, from the card's schedule table"""
    t = re.search(r'<table class="st">([\s\S]*?)</table>', h)
    if not t: return []
    hd = [text_of(x) for x in re.findall(r'<th[^>]*>([\s\S]*?)</th>', t.group(1))]
    out = []; sim = None
    for tr in re.findall(r'<tr([^>]*)>([\s\S]*?)</tr>', t.group(1)):
        if 'slh' in tr[0]:
            sim = re.match(r'Simutrans line (\S+?):', text_of(re.search(r'<b>([\s\S]*?)</b>', tr[1]).group(1))).group(1); continue
        c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr[1])
        if len(c) < 4: continue
        ix = {k: i for i, k in enumerate(hd)}
        ent = c[ix['Terminus entry']]
        o, d = [x.strip() for x in text_of(re.sub(r'<span class="lp[^"]*">[\s\S]*?</span>', '', re.split(r'<span class="lp', ent, maxsplit=1)[0])).split('→')]
        sm = [text_of(x) for x in re.findall(r'<span class="lp st">([\s\S]*?)</span>', ent)]
        sm = [x for x in sm if not x.startswith(('no loop', 'through stop')) and not re.match(r'(stop|entry) \d+ of the', x)]   # pool / circuit order labels are not lines
        line = text_of(c[ix['Line']]) if 'Line' in ix else label
        out.append((sm[0] if sm else (sim or label), line, o, d))
    return out

# ---------------------------------------------------------------------------------------------------------------- GTFS
def gtfs(zp, ymd, lines):
    """{line: [trip]} with trip = dict(id, block, stops=[(name, minute)]) for the given route short names on the day"""
    z = zipfile.ZipFile(zp); T = lambda f: csv.DictReader(io.TextIOWrapper(z.open(f), 'utf-8-sig'))
    d = dt.date(int(ymd[:4]), int(ymd[4:6]), int(ymd[6:])); wd = 'monday tuesday wednesday thursday friday saturday sunday'.split()[d.weekday()]
    cal = {r['service_id']: r for r in T('calendar.txt')}; ex = collections.defaultdict(dict)
    for r in T('calendar_dates.txt'): ex[r['service_id']][r['date']] = r['exception_type']
    def on(sid):
        e = ex[sid].get(ymd)
        if e: return e == '1'
        c = cal.get(sid); return bool(c) and c['start_date'] <= ymd <= c['end_date'] and c[wd] == '1'
    rt = {r['route_id']: (r['route_short_name'], r['route_type']) for r in T('routes.txt') if r['route_short_name'] in lines}
    tr = {r['trip_id']: (rt[r['route_id']][0], r.get('block_id') or '', rt[r['route_id']][1]) for r in T('trips.txt') if r['route_id'] in rt and on(r['service_id'])}
    nm = {r['stop_id']: r['stop_name'].replace('\xa0', ' ') for r in T('stops.txt')}
    S = collections.defaultdict(list)
    for r in T('stop_times.txt'):
        if r['trip_id'] in tr:
            a = r['arrival_time'] or r['departure_time']; p = r['departure_time'] or a
            mm = lambda x: int(x.split(':')[0]) * 60 + int(x.split(':')[1])
            S[r['trip_id']].append((int(r['stop_sequence']), nm[r['stop_id']], mm(p), mm(a)))
    out = collections.defaultdict(list)
    for k, v in S.items():
        v.sort(); out[tr[k][0]].append(dict(id=k, block=tr[k][1], rtype=tr[k][2], stops=[(n, m) for _, n, m, _ in v], arr=v[-1][3]))
    return out

def dedup(seq):
    o = []
    for x in seq:
        if not o or o[-1] != x: o.append(x)
    return o

# ---------------------------------------------------------------------------------------------------------------- the cards
TRAM = 'prague-tram-peak-fleet'; TROL = 'prague-trolleybus-peak-fleet'
TSTATE = '2026-12-22'      # the tram sheet's state (praha README, "Change state 2026-12-22")
TT = json.load(open(os.path.join(PIPE, 'praha', 'data', 'derived', TSTATE, 'timetable.json'), encoding='utf-8'))
NAD = json.load(open(os.path.join(PIPE, 'praha', 'data', 'derived', TSTATE, 'nad.json'), encoding='utf-8'))
TB = json.load(open(os.path.join(PIPE, 'praha-trolleybus', 'data', 'derived', '2026-12-13', 'timetable.json'), encoding='utf-8'))
TST = json.load(open(os.path.join(PIPE, 'praha', 'states', TSTATE + '.json'), encoding='utf-8'))
AL_TRAM = TST['stop_aliases']
TBS = json.load(open(os.path.join(PIPE, 'praha-trolleybus', 'states', '2026-12-13.json'), encoding='utf-8'))
AL_TROL = TBS['stop_aliases']
LATER = set(TBS['gtfs_lines_from']['lines'])                        # 51, 53
def day_txt(raw, ymd):
    d = dt.date(int(ymd[:4]), int(ymd[4:6]), int(ymd[6:])); e = dt.date(int(raw[:4]), int(raw[5:7]), int(raw[8:]))
    return f'PID export of {e.day} {e.strftime("%b")} {e.year}, {d.strftime("%a")} {d.day} {d.strftime("%b")} {d.year}'
TSRC = {}       # tram source key per line: 'tram@<raw>@<day>' from the line's own rows (timetable.json "src")
for L, v in TT['lines'].items():
    sr = v.get('src') or dict(raw=TT['gtfs_raw'], service_date=TT['service_date']); TSRC[L] = f'tram@{sr["raw"]}@{sr["service_date"]}'
SRC = {
    **{k: (os.path.join(PIPE, 'praha', 'data', 'raw', 'gtfs', k.split('@')[1], 'gtfs.zip'), k.split('@')[2], day_txt(k.split('@')[1], k.split('@')[2])) for k in set(TSRC.values())},
    'nad': (os.path.join(PIPE, 'praha', 'data', 'raw', 'gtfs', TST['gtfs']['raw'], 'gtfs.zip'), TST['gtfs']['service_date'], day_txt(TST['gtfs']['raw'], TST['gtfs']['service_date'])),
    'trol': (os.path.join(PIPE, 'praha-trolleybus', 'data', 'raw', 'gtfs', '2026-09-28', 'gtfs.zip'), '20260929', 'PID export of 28 Sep 2026, Tue 29 Sep 2026'),
    'trol2': (os.path.join(PIPE, 'praha-trolleybus', 'data', 'raw', 'gtfs', '2026-12-02', 'gtfs.zip'), '20261215', 'PID export of 2 Dec 2026, Tue 15 Dec 2026'),
}

def entry(tt, line, o, d):
    for x in tt['lines'][line]['schedule']:
        if (x['o'], x['d']) == (o, d): return x
    raise KeyError((line, o, d))

jobs = []    # (cid, sim, line, o, d, every, real, first, last, src key, alias)
# the tram cards of the working-folder sheet (the repo index lists the 12 Oct cards until the next pnpm sync); deleted lines (x30, x37) have no stops
_TH = open(FILE(TRAM), encoding='utf-8').read()
TRAM_IDS = [m.group(1) for m in re.finditer(r'<article class="lc[^"]*" id="([^"]+)"', _TH) if not m.group(1).startswith('x')]
for cid in TRAM_IDS:
    h = article(TRAM, cid); lb = text_of(re.search(r'<span class="lb[^"]*">([\s\S]*?)</span>', h).group(1))
    if cid.startswith('nX'):
        L = cid[1:]
        for x in NAD['lines'][L]['main']:
            s = x['schedule']; jobs.append((cid, L, L, x['o'], x['d'], s['every'], s['real'], s['first'], s['last'], 'nad', {}))
        continue
    for sim, line, o, d in card_rows(h, lb):
        x = entry(TT, line, o, d); jobs.append((cid, sim, line, o, d, x['every'], x['real'], x['first'], x['last'], TSRC[line], AL_TRAM))
for cid in re.findall(r'<article class="lc[^"]*" id="([^"]+)"', open(FILE(TROL), encoding='utf-8').read()):
    h = article(TROL, cid); lb = text_of(re.search(r'<span class="lb[^"]*">([\s\S]*?)</span>', h).group(1))
    for sim, line, o, d in card_rows(h, lb):
        x = entry(TB, line, o, d); jobs.append((cid, sim, line, o, d, x['every'], x['real'], x['first'], x['last'], 'trol2' if line in LATER else 'trol', AL_TROL))

need = collections.defaultdict(set)
for j in jobs: need[j[9]].add(j[2])
FEED = {k: gtfs(SRC[k][0], SRC[k][1], need[k]) for k in need}

out = collections.OrderedDict(); bad = []
for cid, sim, line, o, d, every, real, first, last, sk, al in jobs:
    n = lambda x: al.get(x, x)
    P = [t for t in FEED[sk][line] if (n(t['stops'][0][0]), n(t['stops'][-1][0])) == (o, d)]
    hits = [t for t in P if t['stops'][0][1] % every in real and first <= t['stops'][0][1] <= last]
    if not hits: bad.append((cid, line, o, d)); continue
    seq = lambda t: tuple(dedup([x for x, _ in t['stops']]))
    c = collections.Counter(seq(t) for t in hits); best = max(c, key=lambda s: (c[s], -min(abs(t['stops'][0][1] - 960) for t in hits if seq(t) == s)))
    times = [hm(t['stops'][0][1]) for t in sorted(hits, key=lambda t: t['stops'][0][1]) if seq(t) == best and 900 <= t['stops'][0][1] < 1080]
    other = collections.defaultdict(list)
    for t in sorted(P, key=lambda t: t['stops'][0][1]):
        if seq(t) != best and 900 <= t['stops'][0][1] < 1080: other[seq(t)].append(hm(t['stops'][0][1]))
    oth = []
    for s, v in other.items():
        wo = [x for x in best if x not in s]; al_ = [x for x in s if x not in best]
        # same stops in another order: [x, y] = this variant stops at y before x
        order = [] if wo or al_ else [[s[i + 1], s[i]] for i in range(len(s) - 1) if best.index(s[i]) > best.index(s[i + 1])][:3]
        oth.append(dict(times=v, without=wo, also=al_, order=order))
    out.setdefault(cid, []).append(dict(sim=sim, line=line, fr=o, to=d, stops=list(best), times=times, other=oth, src=SRC[sk][2], **({'untimed': True} if (TT['lines'].get(line, {}) if cid in TRAM_IDS and not cid.startswith('nX') else {}) and entry(TT, line, o, d).get('untimed') else {}),
                                        first_name=best[0], last_name=best[-1]))
if bad: sys.exit('rows with no trip at their own minutes: %s' % bad)

# entries per Simutrans line (stops of the whole round, both ways) must stay under 256
for cid, legs in out.items():
    by = collections.defaultdict(int)
    for g in legs: by[g['sim']] += len(g['stops']) - 1
    for k, v in by.items(): assert v < 256, (cid, k, v)
json.dump(out, open(os.path.join(HERE, 'data', 'praha-koleje_stops.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('stops for', len(out), 'cards,', sum(len(v) for v in out.values()), 'rows ->', 'data/praha-koleje_stops.json')
for cid, legs in out.items():
    print(' ', cid, '; '.join(f"{g['sim']} {g['fr']}→{g['to']} {len(g['stops'])} stops ({len(g['times'])} trips{', ' + str(len(g['other'])) + ' other' if g['other'] else ''})" for g in legs))

# ---------------------------------------------------------------------------------------------------------------- for the report only
if '--report' in sys.argv:
    Z15 = os.path.join(PIPE, 'pid-regional', 'data', 'raw', 'gtfs', '2026-12-03', 'gtfs.zip')
    tl = {j[2] for j in jobs if j[9].startswith(('tram', 'nad'))} | {j[2] for j in jobs if j[9].startswith('trol')}
    F = gtfs(Z15, '20261215', tl | {'14', '16', '42', '275', '232'})
    print('\nTram / trolleybus rows on Tue 15 Dec 2026 (export of 3 Dec): departures in the row window that leave off the row\'s minutes')
    for cid, sim, line, o, d, every, real, first, last, sk, al in jobs:
        n = lambda x: al.get(x, x)
        P = sorted(t['stops'][0][1] for t in F.get(line, []) if (n(t['stops'][0][0]), n(t['stops'][-1][0])) == (o, d) and first <= t['stops'][0][1] <= last)
        off = [hm(x) for x in P if x % every not in real]
        P0 = sorted(t['stops'][0][1] for t in (FEED[sk][line]) if (n(t['stops'][0][0]), n(t['stops'][-1][0])) == (o, d) and first <= t['stops'][0][1] <= last)
        if off or len(P) != len(P0): print(f'  {cid} {line} {o} → {d}: {len(P)} on 15 Dec vs {len(P0)} on the card day; off the minutes: {", ".join(off[:12])}{" …" if len(off) > 12 else ""}')
    print('\nOther lines on 15 Dec:', {k: len(v) for k, v in F.items() if k in ('14', '16', '42', '275', '232')})
    # through / switching: consecutive trips of one block with different line numbers, 13:00-19:00
    print('\nblock_id pairs with two line numbers (13:00-19:00, 15 Dec):')
    blk = collections.defaultdict(list)
    for L, ts in F.items():
        for t in ts:
            if t['block']: blk[t['block']].append((t['stops'][0][1], L, t))
    pairs = collections.Counter(); ex_ = {}
    for b, v in blk.items():
        v.sort(key=lambda x: x[0])
        for (m1, l1, t1), (m2, l2, t2) in zip(v, v[1:]):
            if l1 != l2 and 780 <= m2 < 1140:
                k = (l1, t1['stops'][-1][0], l2, t2['stops'][0][0]); pairs[k] += 1; ex_.setdefault(k, f'{hm(t1["arr"])} → {hm(m2)}')
    print('  blocks with a block_id:', len(blk))
    for k, v in pairs.most_common(): print(f'  {k[0]} ends {k[1]} → {k[2]} leaves {k[3]}: {v} times (e.g. {ex_[k]})')

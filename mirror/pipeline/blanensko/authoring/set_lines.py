"""The line designs of the Blanensko · Boskovicko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 and the 18 Dec 2026 joined-lines rule (timetable of Tue 15 Dec 2026); the reasoning is in
method-check-2026-12-18.md. Simplified and brought to the real frequency on 22 Dec 2026 (no line cut by bus, at most 4 rows, through joins 6, an interval where 4 or more trips run each way): row(), iv(), thr(), ivl(), reasoning in
method-check-2026-12-22.md (231, 231 Rozstání and 272 Slatina corrected the same day: "Thin places corrected" there). Helpers as on the Mladá Boleslav sheet, plus run(): a leg that is one real trip of a through bus (IDS JMK GTFS
block_id of the 28 Sep 2026 feed, the same trips on 15 Dec). Stop names are found by substring among the line's own stops, so a renamed stop
stops the run. Edit and rerun scripts/run.py."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None): return next(t for t in T[L or CUR] if t['sp'] == sp)
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to (its last call at to)
        t = trip(sp); assert d['fr'] in t['S'] and d['to'] in t['S'], f"{CUR} trip {sp}: {d['fr']} -> {d['to']} not on it ({t['S'][0]} -> {t['S'][-1]})"
        i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
        k.setdefault('stops', t['S'][i:j + 1]); k.setdefault('rt', t['times'][j] - t['times'][i])
    if at is not None: d['at'] = at if isinstance(at, list) else [at]
    for x in ('via', 'notvia', 'stops_via'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if at is None and 'knot_at' not in k: k['untimed'] = True
    d.update(k); return d
def leg8(L, *a, **k):
    """a leg run as another line: the bus changes number (its trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return leg(*a, lines=[L], **k)
    finally: CUR = me
RUNS = []                                                # (line, trip) typed by a through line: the base lines skip them
def run(L, sp, fr=None, to=None, timed=True, **k):
    """one real trip of line L, fr to to (default its whole run), as a leg of a through line: its stops, running time and minute.
    timed=False: the bus runs straight on from the trip before (the stop where the number changes gets no time)."""
    global CUR
    me, CUR = CUR, L
    try:
        t = trip(sp); f = S(fr) if fr else t['S'][0]; o = S(to) if to else t['S'][-1]
        i = t['S'].index(f); j = len(t['S']) - 1 - t['S'][::-1].index(o); m = t['times'][i]
        d = dict(fr=f, to=o, lines=[L], stops=t['S'][i:j + 1], rt=t['times'][j] - m, claims=[[L, sp]])
        if timed: d.update(at=[hm(m)], only=[hm(m)], window=[hm(m - 30), hm(m + 90)])
        else: d.update(untimed=True, board=True, note=f'numbered {L} from here, the real {hm(m)}')
        d.update(k); RUNS.append((L, sp, f, m)); return d
    finally: CUR = me
def e(a, b, rt, note='empty, no stops on the way'):
    """an empty run between two stops (the bus goes back to where its next trip starts)"""
    return dict(fr=a, to=b, stops=[a, b], rt=rt, note=note, untimed=True, empty=True)
def sim(name, every, why, *legs, window=None):
    last = [CUR]
    for g in legs:                                       # an empty run keeps the number of the trip before it
        if g.get('untimed') and 'lines' not in g: g['lines'] = list(last)
        last = g.get('lines', [CUR])
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    """a core point: a stop of the line, or (on a joint card) the exact name of a stop of a line it runs on as"""
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def line(L, core, note, *sims, anchor=None, listed=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}), **({'listed': listed} if listed else {}))

def tat(t, stop, last=False):
    """the time a trip calls at a stop (its first call, or last)"""
    i = (len(t['S']) - 1 - t['S'][::-1].index(stop)) if last else t['S'].index(stop)
    return t['times'][i]
def rl(fr, to, sps, L=None, knot=None, **k):
    """a leg typed on the real minutes of the trips sps (every 480 lines): its slots are their times at fr, or at the knot (the slot at fr is
    worked back by the running time fr -> knot); stops and running time of the first of them unless given"""
    global CUR
    me, CUR = CUR, L or CUR
    try:
        f, o = S(fr), S(to); t0 = trip(sps[0])
        assert all((S(knot) if knot else f) in trip(sp)["S"] for sp in sps) and o in t0['S'], f"{CUR} {sps}: {f} -> {o}: " + str([(sp, trip(sp)['S'][0], trip(sp)['S'][-1]) for sp in sps])
        if 'stops' not in k:
            i = t0['S'].index(f); j = len(t0['S']) - 1 - t0['S'][::-1].index(o)
            k['stops'] = t0['S'][i:j + 1]
        if 'rt' not in k:
            # the shortest running time of the trips, so the modelled bus makes every real next departure its trips make
            rts = [tat(t, o, last=True) - tat(t, f) for t in map(trip, sps) if f in t['S'] and o in t['S'] and tat(t, o, last=True) > tat(t, f)]
            k['rt'] = min(rts) if rts else t0['times'][t0['S'].index(o)] - t0['times'][t0['S'].index(f)]
        k.setdefault('lay', 0)                           # a real-minute leg may leave on arrival: the timetable's own 0-minute turns
        if knot:
            kn = S(knot); kr = tat(t0, kn) - tat(t0, f)
            return leg(fr, to, knot=knot, knot_at=[hm(tat(trip(sp), kn)) for sp in sps], knot_rt=kr, **({'lines': [CUR]} if L else {}), **k)
        return leg(fr, to, [hm(tat(trip(sp), f)) for sp in sps], **({'lines': [CUR]} if L else {}), **k)
    finally: CUR = me

B, BO = 'Blansko, ', 'Boskovice, '
BAS, BOAS, BO17, KOS = B + 'autobusové stanoviště', BO + 'autobusové stanoviště', BO + '17. listopadu', BO + 'Kosmonautů'
CH, BRNO, LET, LETZ = 'Černá Hora, náměstí', 'Brno, Královo Pole, nádraží', 'Letovice, železniční stanice', 'Letovice, u školy'
JEV, VO, RAJ, LYS = 'Jevíčko, náměstí', 'Velké Opatovice, autobusové stanoviště', 'Rájec-Jestřebí, železniční stanice', 'Lysice, pohostinství'
SK, OLE, KUN, HS = 'Skalice nad Svitavou, železniční stanice', 'Olešnice, náměstí', 'Kunštát, náměstí', 'Horní Štěpánov, točna'
THRU = 'Through bus (IDS JMK vehicle block of the 28 Sep 2026 feed; the same trips run on 15 Dec).'

# ------------------------------------------------------------------------------------------------ Adamov
def sp_at(fr, times, L=None):
    """the trip numbers of line L (default CUR) that leave fr at these minutes"""
    L = L or CUR; f = S(fr, L); out = []
    for x in times:
        hits = [t['sp'] for t in T[L] if f in t['S'][:-1] and tat(t, f) == lib.tmin(x)]
        assert len(hits) == 1, (L, fr, x, hits); out.append(hits[0])
    return out
REG = 'seznam-autobusu.cz IDS JMK records 1-18 Dec 2026'
NXT = json.load(open(os.path.join(ROOT, 'authoring', 'next_trip.json'), encoding='utf-8'))   # 28 Sep GTFS: a trip's next departure (same trips on 15 Dec)
PRV = {v: k for k, v in NXT.items()}                     # a trip's feed predecessor
ASSUMED = []                                             # links buses() made with no feed evidence (the first free bus at the stop)
def buses(L, sps, why='', names=None):
    """the trips sps of line L grouped by the real buses that run them, each bus one Simutrans line every 480 whose legs are its own trips
    at their real minutes: a trip follows the one before it where the 28 Sep feed gives that next departure (next_trip.json), otherwise
    the bus that arrived first at the stop the trip starts from takes it; a bus that ends away from its first stop goes back empty"""
    tr = sorted((trip(sp, L) for sp in sps), key=lambda t: t['dep']); ch = []
    for t in tr:
        best = None; k = f"{L}/{t['sp']}"
        for c in ch:
            p = c[-1]
            if NXT.get(f"{L}/{p['sp']}") == k: best = c; break
        if best is None and k not in PRV:
            # no feed link either way: the bus is where the trip starts (the same stop, or one of the first stops of the trip / the last
            # of the bus's trip: 17. listopadu and the bus station in Boskovice, the stops round the Letovice centre), and only a bus whose
            # last trip has no next departure in the feed (a bus the feed sends on elsewhere is not free); the first such bus there takes it
            near = lambda p, t: p['S'][-1] == t['S'][0] or p['S'][-1] in t['S'][:3] or t['S'][0] in p['S'][-3:]
            # a link the feed does not give needs a turn of 2 minutes or more (coordinator ruling, 19 Dec 2026)
            ok = [c for c in ch if near(c[-1], t) and c[-1]['arr'] + 2 <= t['dep'] and f"{L}/{c[-1]['sp']}" not in NXT]
            best = min(ok, key=lambda c: c[-1]['arr']) if ok else None
            if best is not None: ASSUMED.append((f"{L}/{best[-1]['sp']}", k))
        (best.append(t) if best is not None else ch.append([t]))
    out = []
    for k, c in enumerate(ch):
        legs = []
        for i, t in enumerate(c):
            gap = t['dep'] - c[i - 1]['arr'] if i else 3
            legs.append(run(L, t['sp'], **({'lay': max(0, min(3, gap))} if i else {})))
        a, b = c[-1]['S'][-1], c[0]['S'][0]
        if a != b:
            rts = [x['times'][x['S'].index(b)] - x['times'][x['S'].index(a)] for x in T[L] if a in x['S'] and b in x['S'] and x['S'].index(a) < x['S'].index(b)]
            legs.append(e(a, b, sorted(rts)[len(rts) // 2] if rts else c[0]['arr'] - c[0]['dep'], 'empty, no stops on the way'))
        nm_ = (names[k] if names and k < len(names) else (L + ('' if k == 0 else ' ' + 'BCDEFGH'[k - 1])))
        desc = ', '.join(f"{hm(t['dep'])} {t['S'][0].split(', ')[-1]} → {t['S'][-1].split(', ')[-1]}" for t in c)
        out.append(sim(nm_, 480, (why + ' ' if why else '') + 'One bus on its real trips: ' + desc + ('; then empty back.' if a != b else '.')
                       + assumed([(L, x['sp']) for x in c]), *legs))
    return out

def assumed(seq):
    """the links of a bus's trips that the feed does not give (next_trip.json), for its card"""
    x = [(p, q) for p, q in zip(seq, seq[1:]) if NXT.get(f"{p[0]}/{p[1]}") != f"{q[0]}/{q[1]}"]
    f = lambda L, sp: f"{hm(trip(sp, L)['dep'])}"
    return (' Assumed links (no next departure in the feed): ' + ', '.join(f"{f(*p)} → {f(*q)}" for p, q in x) + '.') if x else ' Every link is in the feed.'
def chain(name, why, seq, untimed=(), back_rt=None, links=True):
    """one real bus as a Simutrans line every 480: its trips seq [(line, trip)] in order, each at its real minute (untimed: the bus runs
    straight on, the number changes); if it ends away from where it starts it goes back empty (back_rt minutes)"""
    legs = []; prev = None
    for L, sp in seq:
        t = trip(sp, L)
        if (L, sp) in untimed: legs.append(run(L, sp, timed=False))
        else: legs.append(run(L, sp, **({'lay': max(0, min(3, t['dep'] - prev['arr']))} if prev else {})))
        prev = t
    a, b = legs[-1]['to'], legs[0]['fr']
    if a != b:
        assert back_rt, f'{name}: ends at {a}, starts at {b}: give back_rt'
        legs.append(e(a, b, back_rt))
    return sim(name, 480, why + (assumed(seq) if links else ''), *legs)

# ---- plain lines (22 Dec 2026): there and back between one pair of ends, many trips in one row
def row(fr, to, sps, path=None, knot=None, also=(), plus=None, lay=2, own=False, **k):
    """one row of a plain line: the real minutes of the trips sps at fr, or at the stop knot on the way (the slot at fr is worked back by the
    running time fr -> knot of the path); also = minutes with no real trip (at the same stop). Stops and running time are those of the real
    trip `path` (default the first); plus = (stops, minutes) run on past its last stop to the end of the line. own: the row's trips are
    taken off the other rows of the line (as a through leg's trips are)."""
    p = trip(path or sps[0]); f, o = S(fr), S(to); kn = S(knot) if knot else f; i = p['S'].index(f)
    if plus: st, rt = p['S'][i:] + [S(x) for x in plus[0]], p['arr'] - p['times'][i] + plus[1]
    else: j = len(p['S']) - 1 - p['S'][::-1].index(o); st, rt = p['S'][i:j + 1], p['times'][j] - p['times'][i]
    assert st[-1] == o, (CUR, fr, to, st[-1])
    kr = tat(p, kn) - p['times'][i]; at = [hm(tat(trip(sp), kn)) for sp in sps] + list(also)
    assert len(at) <= 8 and len(set(at)) == len(at), (CUR, fr, at)
    k.setdefault('stops', st); k.setdefault('rt', rt)
    d = leg(fr, to, knot=knot, knot_at=at, knot_rt=kr, lay=lay, **k) if knot else leg(fr, to, at, lay=lay, **k)
    if own:
        d['claims'] = [[CUR, sp] for sp in sps]; d['only'] = [hm(lib.tmin(x) - kr) for x in at]
        RUNS.extend((CUR, sp, f, 0) for sp in sps)
    return d
def iv(fr, to, at, path, knot=None, **k):
    """one row of a line at an interval: at = its minute(s) at fr ('H:MM'); stops and running time of the real trip path; read at knot (the
    slots there are at + the running time) where some of the real trips start later on the road"""
    kr = tat(trip(path), S(knot)) - tat(trip(path), S(fr)) if knot else 0
    return row(fr, to, [], path=path, knot=knot, also=[hm(lib.tmin(x) + kr) for x in ([at] if isinstance(at, str) else at)], **k)
def thr(L, sps, fr, to, timed=True, **k):
    """a leg of a through line with several buses: the trips sps of line L, each the run-on of the leg before (IDS JMK vehicle block).
    timed=False: the bus runs straight on and the stop where the number changes gets no time."""
    global CUR
    me, CUR = CUR, L
    try:
        d = row(fr, to, sps, own=True, **k); d['lines'] = [L]
        if not timed:
            real = ', '.join(d.get('knot_at') or d['at'])
            for x in ('at', 'only', 'knot', 'knot_at', 'knot_rt', 'lay', 'core_to'): d.pop(x, None)
            d.update(untimed=True, board=True, note=f'numbered {L} from here, the real {real}')
        return d
    finally: CUR = me

def ivl(L, fr, to, at, sp, timed=True, **k):
    """a leg of a through line that runs at an interval: numbered L, at = the minute (at fr, or at knot); timed=False: the number changes without a time"""
    d = leg8(L, fr, to, *([at] if timed and 'knot' not in k else []), sp=sp, **k); d['lines'] = [L]
    if not timed: d.update(untimed=True, board=True, note=f'numbered {L} from here')
    return d

CUR = '215'; A3, AH = 'Adamov, III točna', 'Adamov, Horka točna'
line(CUR, [A3, 'Adamov, železniční stanice', AH],
 'Adamov town line every 30 minutes, 14 minutes each way: III točna :16 and :46, Horka :13 and :43 (Horka really leaves :10 to :15 and '
 ':45). Two slots stand for trips at other minutes: III točna 13:16 is the 13:25 (9 minutes late in reality), Horka 15:43 is the 15:54 '
 '(11 minutes). 2 buses, as in reality.',
 sim('215', 30, 'III točna – railway station – Horka točna every 30 minutes, 14 minutes each way: III :16 and :46, Horka :13 and :43. '
     'Approximate: III točna 13:16 (the real 13:25) and Horka 15:43 (the real 15:54).',
     leg(A3, AH, 16, sp=37), leg(AH, A3, 13, sp=42)))

CUR = '221'; OK, PP = B + 'Okružní', B + 'Písečná penzion'
line(CUR, [OK, BAS, PP],
 'Every hour Okružní :00 – bus station – Písečná, penzion :29, back at once. One bus all day.',
 sim('221', 60, 'Okružní – bus station – Písečná, penzion, 27 to 29 minutes; the bus turns at Písečná in the same minute. 1 bus.',
     leg(OK, PP, 0, sp=26), leg(PP, OK, 29, sp=27, lay=0)))

CUR = '222'; ZB = B + 'Zborovce'
line(CUR, [BAS, B + 'Sever', ZB],
 'Blansko town line on two routes, each once an hour: bus station – Sever – Zborovce and back, and a loop from the bus station by Sever, Zborovce, Horní Lhota and the '
 'south industrial zone back to the bus station. Three short trips run on as 235 or 231 (cards 235 and 231). Before 22 Dec only the afternoon trips to Zborovce '
 'from 15:03 were typed, and Horní Lhota had no 222.',
 sim('222', 60, 'Every 60, 1 bus: bus station :03 – Sever – Zborovce, 27 minutes; Zborovce :31 back, 24 minutes.',
     iv(BAS, ZB, '12:03', 33), iv(ZB, BAS, '12:31', 38, lay=1)),
 sim('222 Horní Lhota', 60, 'Every 60, 1 bus: bus station :45 – Sever – Zborovce – Horní Lhota – industrial zone – bus station, a one-way loop, 38 minutes.',
     iv(BAS, BAS, '12:45', 23, core_to=B + 'Horní Lhota')))

CUR = '223'; KL, OB, TE = B + 'Klepačov, točna', B + 'Obůrka', B + 'Těchov'
line(CUR, [BAS, B + 'Sever', TE, OB, KL],
 'Bus station – Sever – Češkovice – Obůrka – Těchov, back through the bus station and on to Klepačov, once an hour. Simplified: the real buses leave '
 'the bus station at :36 to :41 (one extra round to Klepačov at 15:05), and from 16:36 they turn at Obůrka, two stops before Těchov; before 22 Dec this was one Simutrans line every 480 with 8 rows.',
 sim('223', 60, 'Every 60, 2 buses: bus station :36 → Těchov, 24 minutes; Těchov :02 → bus station; bus station :36 → Klepačov, točna, 9 minutes; '
     'Klepačov :45 → bus station, 9 minutes. The bus stands at the bus station for about 12 minutes before it goes on to Klepačov, as the real one '
     'does. That stop is on the way, so it is typed real − 60 (no − 1).',
     leg(BAS, TE, 36, sp=19, lay=2, core_to=OB), leg(TE, BAS, knot=OB, knot_at=[5], knot_rt=3, sp=22, rt=22, lay=2),
     leg(BAS, KL, 36, sp=64, tp=True, lay=0), leg(KL, BAS, 45, sp=47, lay=0)),
 sim('223 Klepačov', 480, 'Every 480, 1 bus: bus station 15:05 – Klepačov, točna, 9 minutes; back 15:15, 9 minutes (the real bus goes on to Těchov).',
     row(BAS, KL, [26], own=True), row(KL, BAS, [25], path=47, lay=1, own=True)))

CUR = '226'; SM = B + 'Skalní Mlýn'
line(CUR, [BAS, SM], 'Two afternoon rounds to Skalní Mlýn: bus station 14:05 and 15:20, back 14:21 and 15:35.',
 sim('226', 480, 'Bus station – přehrada – Skalní Mlýn, 10 minutes, on the real minutes. 1 bus.', leg(BAS, SM, ['14:05', '15:20']), leg(SM, BAS, ['14:21', '15:35'])))

# ------------------------------------------------------------------------------------------------ Blansko – Kuřim (152) and Hořice (224)
CUR = '152'; KU, HO = 'Kuřim, železniční stanice', B + 'Hořice'
line(CUR, [KU, 'Lipůvka', BAS, HO],
 'Blansko – Lipůvka – Kuřim, once an hour on two lines, each every two hours: from Kuřim one goes by Svinošice, the other by Svinošice, náves. The 14:05 and the 15:00 from '
 'Kuřim run on at the Blansko bus station as 224 to Hořice (passengers stay on) and come back at 15:30 and 16:20: line 152 + 224. Simplified: the real buses run about '
 'hourly at uneven minutes; before 22 Dec this was three Simutrans lines, one for each bus, with 6 to 8 rows each.',
 sim('152', 120, 'Every 120, 1 bus: Blansko, bus station :30 in odd hours – Lipůvka – Kuřim, railway station, 30 minutes; Kuřim :33 in even hours back by Svinošice, 33 minutes. '
     'It calls at Kuřim, TE both ways; really only the 17:20 and the 18:02 do.', iv(BAS, KU, '13:30', 29), iv(KU, BAS, '12:33', 32)),
 sim('152 Svinošice, náves', 120, 'Every 120, 1 bus: Blansko, bus station :30 in even hours – Lipůvka – Kuřim, railway station, 30 minutes; Kuřim :33 in odd hours back by Svinošice, '
     'náves, 29 minutes.', iv(BAS, KU, '12:30', 29), iv(KU, BAS, '13:33', 18)),
 sim('152 + 224', 480, 'Every 480, 2 buses: Kuřim 14:05 and 15:00 as 152 to the Blansko bus station, 29 minutes, on at 14:36 and 15:36 as 224 to Hořice, 12 minutes; '
     'back 15:00 and 16:00 as 224 to the bus station, 13 minutes, and at 15:30 and 16:20 as 152 to Kuřim, 28 minutes.',
     thr('152', [22, 26], KU, BAS), thr('224', [63, 65], BAS, HO), thr('224', [66, 68], HO, BAS), thr('152', [25, 27], BAS, KU)))
CUR = '224'
line(CUR, [BAS, HO], 'Blansko – Olešná – Hořice: bus station 12:36, 13:36, 14:36, 15:36, 17:06, 18:36, Hořice 13:00, 14:00, 15:00, 16:00, 17:30, '
     '19:00. The 14:36 and 15:36 are 152 buses from Kuřim (card 152); the 12:36 / 13:00 bus runs on as 222 and 235 (card 235).',
 sim('224', 480, 'Bus station – Olešná – Hořice, 12 minutes, the real 13:36, 17:06, 18:36 and back 14:00, 17:30, 19:00.',
     rl(BAS, HO, sp_at(BAS, ['13:36', '17:06', '18:36'])), rl(HO, BAS, sp_at(HO, ['14:00', '17:30', '19:00']))))


CUR = '230'; OL = 'Olomučany, točna'
line(CUR, [BAS, OL], 'Blansko – Olomučany, once an hour. Simplified on 22 Dec: the real bus makes seven rounds between 11:40 and 19:51 at uneven minutes; before, five of '
     'them were typed one by one.',
 sim('230', 60, 'Every 60, 1 bus: Blansko, bus station :40 – Olomučany, točna, 10 minutes; Olomučany :09 back, 11 minutes.',
     iv(BAS, OL, '12:40', 41), iv(OL, BAS, '12:09', 42)))

CUR = '231'; ST, KR, LIP, BAL, LSK = 'Studnice', 'Krasová', 'Lipovec, točna', 'Rozstání, křižovatka Baldovec', 'Lipovec, škola'
line(CUR, [BAS, 'Jedovnice, náměstí', KR, 'Lipovec', ST],
 'Blansko – Jedovnice – Krasová – Lipovec – Studnice, once an hour, past Rozstání at the crossroads (Rozstání, křižovatka). The two buses that go through the village of Rozstání (14:43 and 18:43 from Blansko) are a line of their own. Another line runs as far as '
 'Lipovec, točna every two hours for the shorter real trips (to Krasová, Kotvrdovice and Lipovec); the 14:19 to Krasová is a 222 bus running on. Simplified: the real buses take several roads (by Rudice, '
 'Vilémovice, Krasová, Rozstání or none of them); before 22 Dec this was four Simutrans lines, one for each bus.',
 sim('231', 60, 'Every 60, 3 buses: Blansko, bus station :43 – Rudice – Jedovnice – Krasová – Lipovec – Rozstání, křižovatka – Studnice, 54 minutes; Studnice :22 '
     'back by Lipovec, škola and Krasová, 62 minutes.', leg(BAS, ST, 43, sp=45, lay=2), leg(ST, BAS, 22, sp=48, lay=2)),
 sim('231 Rozstání', 480, 'Every 480, 1 bus: Blansko, bus station 14:43 and 18:43 – Rudice – Jedovnice – Krasová – Lipovec, točna – Rozstání, obchod – Studnice, 60 minutes; then empty to '
     'Blansko (60 minutes, as the way out). The hourly 231 leaves Blansko at the same minute; really two buses leave at 14:41 and 14:43, but only one at 18:43.',
     row(BAS, ST, [57, 49], own=True), e(ST, BAS, 60)),
 sim('231 Lipovec', 120, 'Every 120, 1 bus: Blansko, bus station :15 in odd hours – Jedovnice – Krasová – Lipovec, točna, 44 minutes; back :10 in even hours, 45 minutes. The real '
     'trips are the 13:13 to Kotvrdovice, the 15:17 to Krasová, the 15:39 and the 16:15 to Lipovec, and back 14:23 from Kotvrdovice and 17:32 from Lipovec.',
     iv(BAS, LIP, '13:15', 71, core_to=KR, notvia=[ST]), iv(LIP, BAS, '14:10', 72, knot='Kotvrdovice, horní konec', notvia=[ST])),
 sim('222 + 231', 480, THRU + ' Zborovce 14:10 as 222 to the bus station, on at 14:19 as 231 to Krasová (14:48), back from Krasová at 15:19 '
     'as 231, then empty to Zborovce (9 minutes, as the 222 from Zborovce).',
     run('222', 143), run('231', 121, timed=False), run('231', 122), e(BAS, S(ZB, '222'), 9, 'empty, no stops on the way')))

CUR = '232'; VY, DR, NI = 'Vysočany', 'Drahany', 'Niva, čekárna'
line(CUR, [BAS, 'Ostrov u Macochy, u rybníka', 'Holštejn', VY, DR],
 'Blansko – Ostrov u Macochy – Holštejn – Šošůvka – Vysočany, once an hour, and single trips on to Niva, Drahany and Lipovec. Before 22 Dec the Vysočany trips were four '
 'departures typed one by one, though the real buses keep :40 from Blansko and :41 to :44 from Vysočany from 12:40 to 19:40.',
 sim('232', 60, 'Every 60, 2 buses: Blansko, bus station :40 – Ostrov u Macochy, léčebna – Holštejn – Šošůvka – Vysočany, 43 minutes; Vysočany :44 back, 39 minutes. The 15:40 '
     'really skips Holštejn, and only the 12:40 and the 14:40 call at léčebna.', iv(BAS, VY, '12:40', 121, notvia=[NI]), iv(VY, BAS, '12:44', 52)),
 sim('232 Niva', 480, 'Bus station – Ostrov u Macochy, léčebna – Vysočany – Niva, the real 13:40, back 14:38. 1 bus.', rl(BAS, NI, [1]), rl(NI, BAS, [4])),
 sim('232 Drahany', 480, 'Bus station – Vysočany – Otinoves – Drahany, the real 14:11 (49 minutes); back from Drahany as the 12:25 from Bousín runs. 1 bus.',
     rl(BAS, DR, [41]), rl(DR, BAS, [46])),
 sim('232 Lipovec', 480, 'Every 480, 1 bus: Blansko, bus station 12:00 and 13:40 – Ostrov u Macochy – Holštejn – Lipovec, 32 minutes; back 12:38 and 14:18, 36 minutes. No real bus leaves '
     'Blansko at 12:00; it brings out the bus of the 12:38.', row(BAS, 'Lipovec', [105], also=['12:00']), row('Lipovec', BAS, [106, 104])))

CUR = '233'; ZS, SLO, BNE = 'Žďárná, škola', 'Sloup', 'Benešov'
line(CUR, [BAS, B + 'Těchov', SLO, ZS],
 'Blansko – Těchov – Vavřinec – Sloup – Němčice – Žďárná – Benešov, once an hour. Simplified on 22 Dec: the real buses leave Blansko at :39 (also 14:35 and 15:11), some '
 'turn at Sloup, Němčice or Žďárná; before, three of the eight afternoon departures were on this card and one in an 8-row line with 152.',
 sim('233', 60, 'Every 60, 3 buses: Blansko, bus station :39 – Sloup – Žďárná, škola – Benešov, 54 minutes; Benešov :22 back the same way (Žďárná, škola :32), 56 minutes.',
     iv(BAS, BNE, '12:39', 283, core_to=SLO, rt=54), iv(BNE, BAS, '12:22', 56, knot=SLO)))

CUR = '234'; LR = 'Lhota Rapotina'
line(CUR, [BAS, 'Rájec-Jestřebí, náměstí', LR, BOAS, BO17],
 'Blansko – Rájec-Jestřebí – Doubravice – Boskovice every 30 minutes, on two hourly lines that leave Blansko by different roads. Simplified on 22 Dec: the real buses run every 30 '
 'minutes with a few more at school time.',
 sim('234', 60, 'Every 60, 2 buses: Blansko, bus station :55 by Svitavská – Rájec-Jestřebí – Doubravice – Boskovice, bus station – 17. listopadu, 38 minutes; 17. listopadu :53 back, 40 '
     'minutes.', iv(BAS, BO17, '12:55', 144, core_to=BOAS), iv(BO17, BAS, '12:53', 17, knot=BOAS)),
 sim('234 poliklinika', 60, 'Every 60, 2 buses: Blansko, bus station :25 by the poliklinika – Rájec-Jestřebí – Doubravice – Boskovice, bus station – 17. listopadu, 40 minutes; 17. listopadu '
     ':23 back, 40 minutes.', iv(BAS, BO17, '12:25', 148, core_to=BOAS), iv(BO17, BAS, '12:23', 17, knot=BOAS)))

CUR = '235'; LO, LOS = 'Lomnice, náměstí', 'Lomnice, škola'
line(CUR, [BAS, RAJ, CH, LO],
 'Blansko – Rájec-Jestřebí – Černá Hora – Žernovník – Lomnice, once an hour. The 13:30 to Lomnice and the 14:36 back, the 14:21 to Lysice and the 17:25 to '
 'Žernovník are buses that change number (the other lines on this card). Simplified: some real trips turn at Černá Hora, Lubě or Rašov; '
 'before 22 Dec the Lomnice trips were three Simutrans lines, one for each bus.',
 sim('235', 60, 'Every 60, 3 buses: Blansko, bus station :25 – Rájec-Jestřebí – Černá Hora – Lubě – Lomnice, škola, 66 minutes; Lomnice, škola :34 back by Lubě, 65 minutes. Really '
     'some trips skip Lubě: the 14:25 and the 15:25 out, and all but the 18:30 back.',
     leg(BAS, LOS, 25, stops=trip(66)['S'] + [LOS], rt=66, lay=2, core_to=CH), leg(LOS, BAS, knot=LO, knot_at=[36], knot_rt=2, stops=[LOS] + trip(67)['S'], rt=65, lay=2, core_to=CH)),
 sim('224 + 222 + 235', 480, THRU + ' Bus station 12:36 as 224 to Hořice and back (13:13), on at 13:16 as 222 to the south industrial zone and '
     'at 13:30 as 235 through Spešov, horní část and Dolní Lhota, škola to Lomnice, škola (14:31); back from there at 14:36 as 235 to Blansko '
     '(15:33). The round closes at the bus station.',
     run('224', 5), run('224', 6), run('222', 129), run('235', 124), run('235', 123)),
 sim('222 + 235 Lysice', 480, THRU + ' Bus station 14:11 as 222 to the south industrial zone, on at once as 235 to Lysice (14:48), then empty to '
     'Blansko (33 minutes, as the way out).', run('222', 161), run('235', 14, timed=False), e(LYS, BAS, 33, 'empty, no stops on the way')),
 sim('235 + 313', 480, THRU + ' Bus station 17:25 as 235 to Žernovník, on at once as 313 to Újezd u Černé Hory (18:10), then empty to Blansko '
     '(45 minutes, as the way out).', run('235', 24), run('313', 103, timed=False), e(S('Újezd u Černé Hory', '313'), BAS, 45, 'empty, no stops on the way')))

CUR = '240'; SL = 'Sloup'
line(CUR, [RAJ, 'Kuničky', 'Petrovice', SL],
 'Rájec-Jestřebí – Kuničky – Karolín – Petrovice – Sloup, once an hour. Simplified: the real buses leave Rájec at :44 to :46 every hour and Sloup at uneven '
 'minutes, some skip Kuničky, and one round (14:29, back 15:00) turns there; before 22 Dec this was two Simutrans lines, one for each bus, with 6 rows each.',
 sim('240', 60, 'Every 60, 2 buses: Rájec-Jestřebí, railway station :45 – Kuničky – Karolín – Petrovice – Žďár – Sloup, 40 minutes; Sloup :38 back the same way, 40 '
     'minutes.', leg(RAJ, SL, 45, sp=29, lay=2), leg(SL, RAJ, 38, sp=24, lay=2)))

CUR = '250'; HR = BO + 'hřbitov'; KTE = 'Kuřim, TE'
HRTAIL = ([BO + 'Hybešova', BO + 'Na Výsluní', BO + 'Svatopluka Čecha', HR], 8)     # Kosmonautů -> hřbitov as the 13:52 from Skalice runs
line(CUR, [BRNO, CH, SK, BOAS, KOS],
 'Boskovice – Skalice nad Svitavou – Černá Hora, and on as 301 to Brno, once an hour: the number changes at Černá Hora and passengers stay on. The trip from the '
 'Boskovice cemetery and the bus to the factory at Kuřim, TE are lines of their own. Simplified: the real buses leave '
 'Kosmonautů at :16 to :19 and Brno at :01 to :06, with extra trips between, some only to Skalice or Černá Hora; before 22 Dec this was eight Simutrans lines, one for each bus, with 3 to 8 rows each.',
 sim('250 + 301', 60, 'Every 60, 3 buses: Brno, Královo Pole :01 as 301 to Černá Hora and straight on as 250 to Boskovice, Kosmonautů, 78 minutes; Kosmonautů :19 as 250 to '
     'Černá Hora, on at :55 as 301 to Brno, 62 minutes. The bus runs round the loop at Kosmonautů and leaves in the minute it arrives, as the real 16:19 does.',
     ivl('301', BRNO, CH, 1, 73, lay=2, notvia=[LYS]), ivl('250', CH, KOS, None, 303, timed=False),
     ivl('250', KOS, CH, None, 66, knot=BOAS, knot_at=[27], knot_rt=8, lay=0), ivl('301', CH, BRNO, 55, 70, lay=1, notvia=[LYS])),
 sim('250 + 301 hřbitov', 480, 'Every 480, 1 bus: Boskovice, hřbitov 15:04 as 250 to Černá Hora, on at 15:55 as 301 to Brno, Královo Pole (16:22); '
     'back 17:06 as 301 to Černá Hora and straight on as 250 to Kosmonautů (18:16) and the cemetery (18:24; the real bus turns at Kosmonautů).',
     thr('250', [12], HR, CH), thr('301', [374], CH, BRNO), thr('301', [373], BRNO, CH), thr('250', [21], CH, HR, timed=False, plus=HRTAIL)),
 sim('250 + 301 Kuřim', 480, 'Every 480, 1 bus: Boskovice, Kosmonautů 16:47 as 250 to Černá Hora, on at 17:25 as 301 to Kuřim, TE (17:43); back 18:11 '
     'as 301 to Černá Hora, on at 18:39 as 250 to Kosmonautů (19:16) and straight on to Skalice (19:32), then at once back to Kosmonautů (19:58). The 16:47 really starts at '
     '17. listopadu at 16:50, where the 19:32 ends.',
     thr('250', [106], KOS, CH, knot=BOAS, path=24), thr('301', [308], CH, KTE), thr('301', [307], KTE, CH), thr('250', [105], CH, KOS),
     thr('250', [108], KOS, SK, timed=False), thr('250', [107], SK, KOS, path=301, core_to=BOAS, lay=0)))

CUR = '301'; OLE, BY = 'Olešnice, náměstí', 'Bystré, městský úřad'
line(CUR, [BRNO, CH, LYS, KUN, OLE, BY],
 'Brno, Královo Pole – Lipůvka – Černá Hora – Lysice – Kunštát once an hour, every two hours another bus on to Olešnice, and two trips to Bystré and one to Rovečné. The short '
 'trips to Černá Hora run on as 250 (card 250); the 14:31 to Lysice runs on as 257 (card 257), the 14:35 from Lysice comes from 257 (card 251). Simplified: the real '
 'buses leave Brno at uneven minutes, and some end at Lysice or go on to Olešnice. The 16:31, 17:46 and 18:56 from Brno are buses going home and are left off.',
 sim('301', 60, 'Every 60, 2 buses: Brno, Královo Pole :16 – Černá Hora – Lysice – Kunštát, 50 minutes; Kunštát :13 back, 49 minutes. In the afternoon the real buses out take 10 '
     'minutes longer.', iv(BRNO, KUN, '12:16', 51, notvia=[OLE]), iv(KUN, BRNO, '12:13', 66, notvia=[OLE])),
 sim('301 Olešnice', 120, 'Every 120, 2 buses: Brno, Královo Pole :46 in even hours – Kunštát – Makov, hájenka – Olešnice, 73 minutes; Olešnice :25 in even hours back past Zbraslavec, závod Best, 67 '
     'minutes.', iv(BRNO, OLE, '12:46', 91, notvia=['Rovečné']), iv(OLE, BRNO, '12:25', 82)),
 sim('301 Rovečné', 480, 'Brno, Královo Pole – Kunštát – Velké Tresné, závod – Rovečné, the real 11:26 and back 13:11 (repeats 19:26 / 21:11). '
     'The factory stop at Velké Tresné has no other bus. 1 bus.', rl(BRNO, 'Rovečné', [43]), rl('Rovečné', BRNO, [72])),
 sim('301 Bystré', 480, 'Every 480, 2 buses: Brno, Královo Pole 13:56 and 15:46 – Kunštát – Olešnice – Rovečné – Bystré, 103 minutes; back 16:20 and '
     '18:00 by Makov and Kunštát, Sychotín, 92 minutes. The 15:46 really skips Zbraslavec, závod Best and takes 110 minutes; the 16:20 really goes by Makov, hájenka.',
     row(BRNO, BY, [57, 81], own=True, lay=3), row(BY, BRNO, [114, 106], own=True, lay=3)))

# ------------------------------------------------------------------------------------------------ Boskovice
CUR = '251'; SEB = 'Šebetov'
RB = trip(8)['S']; RB = RB[:RB.index('Velké Opatovice, závod') + 1] + ['Borotín'] + RB[RB.index('Velké Opatovice, závod') + 1:]     # back as the 16:27, by Borotín as the 15:01 (+4 min)
line(CUR, [BOAS, SEB, VO, JEV],
 'Boskovice – Šebetov – Velké Opatovice – Jevíčko once an hour, and every two hours a bus from Rájec-Jestřebí by Borotín; one round goes by Uhřice. Through buses run besides: Jevíčko 13:27 '
 '(from Horní Štěpánov, on to Lysice and Brno), Boskovice 13:47 (on to Horní Štěpánov, back from Jevíčko 15:31) and 16:48 (from Brno), and two buses to Šebetov that run on as 277. '
 'Simplified on 22 Dec: the real buses leave Boskovice at :47 to :50 and :17 to :18; before, three of the 16 were typed on line 251, and the runs Horní Štěpánov – Brno and Brno – Jevíčko '
 'were one line with 8 rows and five line numbers; now each is a line of its own that goes back empty.',
 sim('251', 60, 'Every 60, 2 buses: Boskovice, bus station :48 – Knínice – Šebetov – Velké Opatovice – Jevíčko, 45 minutes; Jevíčko :35 back, 42 minutes (the real buses leave at :27 to '
     ':31).', iv(BOAS, JEV, '12:48', 77, notvia=[RAJ]), iv(JEV, BOAS, '12:35', 64)),
 sim('251 Rájec', 120, 'Every 120, 2 buses: Rájec-Jestřebí, railway station :53 in even hours – Boskovice – Šebetov – Borotín – Velké Opatovice – Jevíčko, 74 minutes; Jevíčko :27 in even hours '
     'back the same way (the real 16:27 skips Borotín), 67 minutes. The real buses leave Rájec at 14:53, 15:53, 16:53 and 17:53 and Jevíčko for Rájec at 16:27.',
     iv(RAJ, JEV, '12:53', 79, core_to=VO), leg(JEV, RAJ, '12:27', stops=RB, rt=67, lay=2, core_to=BOAS)),
 sim('251 Uhřice', 480, 'Every 480, 1 bus: Jevíčko 13:57 by Borotín, Uhřice and Sudice, Semíč to Boskovice (14:47), 50 minutes; back 14:50 by Semíč and Velké Opatovice to Jevíčko (15:30), 40 '
     'minutes.', row(JEV, BOAS, [78], own=True), row(BOAS, JEV, [87], own=True)),
 chain('291 + 251 + 257 + 301', 'Every 480, 1 bus: Jevíčko 12:15 as 291 to Horní Štěpánov and back at 12:57, on at 13:27 as 251 to Boskovice, there straight '
       'on as 257 to Lysice and as 301 to Brno, Královo Pole (15:12); then empty to Jevíčko. Passengers stay on from Horní Štěpánov to Brno.',
       [('291', 5), ('291', 8), ('251', 4), ('257', 91), ('301', 344)], untimed={('257', 91), ('301', 344)}, back_rt=105, links=False),
 chain('301 + 250 + 251', 'Every 480, 1 bus: Brno, Královo Pole 15:31 as 301 to Černá Hora, straight on as 250 to the Boskovice bus station (16:33), on at '
       '16:48 as 251 to Jevíčko (17:33); then empty to Brno. Passengers stay on from Brno to Jevíčko.',
       [('301', 343), ('250', 123), ('251', 3)], untimed={('250', 123)}, back_rt=107, links=False),
 sim('251 + 291', 480, THRU + ' Boskovice 13:47 as 251 to Jevíčko, on at 14:35 as 291 to Horní Štěpánov and back to Jevíčko (15:30), on '
     'at 15:31 as 251 to Boskovice (16:11).', run('251', 7), run('291', 7), run('291', 10, lay=0), run('251', 66)),
 sim('251 + 277', 480, THRU + ' Boskovice 14:07 as 251 to Šebetov, on at 14:24 as 277 through Vanovice and Vísky to Letovice (14:52), back '
     'at 15:06 as 277 to Šebetov (15:35); then empty to Boskovice (16 minutes, as 251 Boskovice – Šebetov).',
     run('251', 147), run('277', 18, timed=False), run('277', 23), e(SEB, BOAS, 16, 'empty, no stops on the way')),
 sim('251 + 277 Nové Sady', 480, THRU + ' Boskovice 14:45 as 251 to Šebetov, on at once as 277 round the castle to Horní Štěpánov, Nové Sady '
     '(15:26), back 15:48 to Šebetov (16:05); then empty to Boskovice. 1 bus.',
     run('251', 141), run('277', 21, timed=False), run('277', 22), e(SEB, BOAS, 16, 'empty, no stops on the way (16 minutes, as 251 Boskovice – Šebetov)')))

CUR = '252'
line(CUR, [BOAS, 'Sudice'], 'A loop from Boskovice through Bačov, Sudice and the business park, 28 minutes: 12:55, 15:05, 17:15.',
 sim('252', 480, 'Bus station – Sudice – bus station, the real 12:55, 15:05 and 17:15. 1 bus.', leg(BOAS, BOAS, ['12:55', '15:05', '17:15'], sp=61)))

CUR = '253'
line(CUR, [BO17, BOAS, 'Svitávka, náměstí', 'Pamětice', VO],
 'Boskovice – Svitávka – Míchov – Pamětice – Velké Opatovice, hourly: Boskovice bus station :40 (from 17. listopadu at :36; 18:53 last), '
 'Velké Opatovice :37, typed on the real minutes, read at the Boskovice bus station.',
 sim('253', 480, 'Boskovice, bus station – Svitávka – Vísky – Pamětice – Velké Opatovice, 41 to 45 minutes: 12:40, 13:40, 14:40, 15:40, 16:40, '
     '17:40, 18:53 and back 12:37, 13:37, 14:37, 15:38, 16:37, 17:37, 18:37.',
     rl(BOAS, VO, [65, 13, 9, 63, 19, 21, 23]), rl(VO, BOAS, [66, 42, 14, 16, 64, 20, 22])))

CUR = '254'; TR = 'Letovice, Třebětín'
line(CUR, [BO17, BOAS, 'Chrudichromy', LET, TR],
 'Boskovice – Chrudichromy – Letovice, once an hour, and four trips each way on to Třebětín or Meziříčko. The 13:40 from Sušilova ZŠ II to Třebětín and back at 14:23 runs on '
 'at Letovice as 255 to Boskovice (254 + 255). Simplified: the real buses leave Letovice at :43 and Boskovice at uneven minutes; most go by the industrial zone, three by STS; before '
 '22 Dec two of the four Simutrans lines were one bus each, with 4 and 7 rows.',
 sim('254', 120, 'Every 120, 1 bus: Boskovice, 17. listopadu :13 in even hours by the industrial zone – Chrudichromy – Letovice, railway station, 27 minutes; Letovice :43 in even hours back the '
     'same way, 30 minutes; 17. listopadu :15 in odd hours by STS, 25 minutes; Letovice :43 in odd hours back by STS, 28 minutes.',
     iv(BO17, LET, '12:13', 25, knot=BOAS, notvia=[TR]), iv(LET, BO17, '12:43', 26, core_to=BOAS, notvia=[TR]),
     iv(BO17, LET, '13:15', 401, knot=BOAS, notvia=[TR]), iv(LET, BO17, '13:43', 42, core_to=BOAS, notvia=[TR])),
 sim('254 Třebětín', 480, 'Every 480, 1 bus: Boskovice, bus station 12:47 and 14:48 – Letovice – Meziříčko – Třebětín, 35 minutes; Třebětín 13:24 and 15:24 back, 46 minutes. The 15:24 really ends '
     'at the Letovice railway station.', row(BOAS, TR, [35, 29], own=True), row(TR, BOAS, [32, 40], core_to=LET, lay=1, own=True)),
 sim('254 Meziříčko', 480, 'Every 480, 1 bus: Boskovice, bus station 15:48 straight to Třebětín, 28 minutes; Třebětín 16:17 back, 53 minutes; Boskovice, bus station 17:48 – Letovice – Meziříčko, '
     '27 minutes; Meziříčko 18:39 back, 31 minutes.',
     row(BOAS, TR, [37], own=True), row(TR, BOAS, [44], lay=1, own=True), row(BOAS, 'Letovice, Meziříčko', [41], own=True), row('Letovice, Meziříčko', BOAS, [82], own=True)),
 sim('254 + 255', 480, THRU + ' Boskovice, Sušilova ZŠ II 13:40 as 254 to Třebětín (14:23), back at once to the Letovice railway station and on at '
     '14:30 as 255 through Svitávka to Boskovice, 17. listopadu (14:57); then empty to Sušilova. 1 bus.',
     run('254', 31), run('254', 36, lay=0), run('255', 34), e(BO17, S(BO + 'Sušilova ZŠ II'), 4, 'empty, no stops on the way (about 4 minutes across the town)')))

CUR = '255'
line(CUR, [BO17, BOAS, 'Svitávka, náměstí', LET],
 'Boskovice – Svitávka – Letovice, once an hour. The 14:30 from Letovice is the 254 bus from Třebětín (card 254). Simplified: the real buses leave Boskovice at :06 (also '
 '14:37) and Letovice at uneven minutes; before 22 Dec this was four Simutrans lines, one for each bus.',
 sim('255', 60, 'Every 60, 1 bus: Boskovice, 17. listopadu :04 – Svitávka – Letovice, railway station, 27 minutes; Letovice :33 back, 27 minutes. The real 13:34 calls at Letovice, u školy too.',
     leg(BO17, LET, knot=BOAS, knot_at=[9], knot_rt=5, sp=103, lay=2), leg(LET, BO17, 33, sp=34, lay=2, core_to=BOAS)))

CUR = '256'; RH = 'Rozseč nad Kunštátem, hájenka'
line(CUR, [BO17, SK, KUN, OLE],
 'Boskovice – Skalice – Sebranice – Kunštát – Olešnice on two roads: by Petrov and Sulíkov once an hour, by Makov, Rozseč and Louka every two hours. Simplified on 22 Dec: the real '
 'buses keep :41 from Boskovice and :13 from Olešnice, and some turn at Kunštát; before, six of the 12 afternoon departures were typed one by one. Line 265 to the factory at Sebranice, ALPS is '
 'a card of its own.',
 sim('256', 60, 'Every 60, 3 buses: Boskovice, 17. listopadu :41 – Skalice – Kunštát – Petrov – Sulíkov – Olešnice, 59 minutes; Olešnice :13 back by Sebranice, ALPS, 61 minutes.',
     iv(BO17, OLE, '12:41', 81, notvia=[RH]), iv(OLE, BO17, '12:13', 84, notvia=[RH])),
 sim('256 Rozseč', 120, 'Every 120, 1 bus: Boskovice, 17. listopadu :11 in odd hours – Kunštát – Makov – Rozseč – Louka – Olešnice, 58 minutes; Olešnice :11 in even hours back, 58 minutes. The real '
     'trips are 14:14, 15:11 and 17:45, back 14:46.', iv(BO17, OLE, '13:11', 91, via=[RH]), iv(OLE, BO17, '14:11', 158, via=[RH])))

CUR = '265'; ALPS = 'Sebranice, ALPS'
line(CUR, [BO17, BOAS, ALPS], 'Boskovice – Sebranice, ALPS, the bus to the factory for the shift change at about 14:00 (also about 22:00 and 6:00). A second and a third bus run at the same time '
     '(12:39, 13:20, back 13:59) and are left off.',
 sim('265', 480, 'Every 480, 1 bus: Boskovice, bus station 13:16 – Skalice – Sebranice, ALPS, 14 minutes; back 13:59 straight by Mladkov, 9 minutes.',
     row(BOAS, ALPS, [505], own=True), row(ALPS, BOAS, [508], own=True)))

CUR = '257'; KOZ, HOD = 'Kozárov', 'Hodonín u Kunštátu'
line(CUR, [BOAS, SK, LYS, KOZ, HOD, OLE],
 'Boskovice – Skalice – Lysice, then either round Brumov to Hodonín u Kunštátu and Olešnice (line 257, once an hour) or through Štěchov to Kozárov (every 90 minutes). '
 'The 14:09 from Boskovice runs on at Lysice as 301 to Brno (card 251), and a 301 from Brno comes on as 257 to Boskovice (301 + 257). Simplified: some real trips turn at '
 'Lysice or Hodonín; before 22 Dec this was seven Simutrans lines, one for each bus.',
 sim('257', 120, 'Every 120, 3 buses: Boskovice, 17. listopadu :16 every hour – Lysice – Brumov – Hodonín – Olešnice, 86 minutes; Olešnice :50 back, in odd hours by Louka and Brumov, 83 '
     'minutes, in even hours by Lhota u Olešnice and Louka, 84 minutes. Four of the five real trips out end at Hodonín.',
     iv(BO17, OLE, '12:16', 11, knot=BOAS, core_to=HOD, rt=86), iv(OLE, BO17, '13:50', 128, plus=([BO17], 3), core_to=HOD),
     iv(BO17, OLE, '13:16', 11, knot=BOAS, core_to=HOD, rt=86), iv(OLE, BO17, '12:50', 106, plus=([BO17], 3), core_to=HOD, rt=84)),
 sim('257 Kozárov', 90, 'Every 90, 2 buses: Boskovice, 17. listopadu 12:40, 14:10, 15:40, 17:10, 18:40 – Voděrady – Lysice – Štěchov – Kozárov, 50 minutes; Kozárov 12:02, 13:32, 15:02, 16:32, '
     '18:02, 19:32 back, 48 minutes.',
     leg(BO17, KOZ, knot=BOAS, knot_at=['12:45'], knot_rt=5, sp=307, lay=2, core_to=LYS, notvia=[HOD]), leg(KOZ, BO17, '12:02', sp=14, lay=2, core_to=LYS)),
 sim('257 Lysice', 480, 'Every 480, 1 bus: Boskovice, 17. listopadu 14:18 by Krhov, Pohodlí and Lysice, výzkum to Lysice, 30 minutes; back 15:50 the same way, 24 minutes. The real trips go on to '
     'Hodonín and come from Olešnice.', row(BO17, LYS, [13]), row(LYS, BO17, [16])),
 sim('301 + 257', 480, THRU + ' Brno, Královo Pole 14:31 as 301 to Lysice, on at 15:19 as 257 to Boskovice, 17. listopadu (15:48); then empty '
     'to Brno. 1 bus.', run('301', 67), run('257', 186, timed=False), e(BO17, BRNO, 77, 'empty, no stops on the way (77 minutes, as the way out)')))

CUR = '258'; OBH, OBR, DZ = 'Obora, Hutě', 'Obora', 'Doubravice, železniční stanice'
line(CUR, [SK, OBH, OBR, DZ],
 'Skalice nad Svitavou station – Obora – Obora, Hutě, and one bus from the Boskovice school that also runs to the Doubravice station. Two trips are through buses from 250: 12:56 to Obora, Hutě (back to '
 'Boskovice 13:11) and 18:55 to Obora (card 259). Simplified: before 22 Dec the afternoon was one Simutrans line of one bus with 8 rows.',
 sim('258', 480, 'Every 480, 1 bus: Skalice 14:58, 15:29, 17:39 – Obora – Obora, Hutě, 12 minutes; Hutě 15:11, 15:49, 17:53 back, 10 minutes. The 15:29 and '
     'the 17:39 really turn at Obora, one stop before Hutě.',
     row(SK, OBH, [7, 9, 13], core_to=OBR), row(OBH, SK, [10, 12], also=['17:55'], knot=OBR, lay=1)),
 sim('258 Doubravice', 480, 'Every 480, 1 bus: Boskovice, Sušilova ZŠ II 14:06 by Lhota Rapotina – Skalice – Obora, Hutě, 33 minutes; Hutě 14:42 to Skalice, 10 minutes; Skalice 16:27 – Obora – Doubravice, '
     'railway station, 14 minutes; Doubravice 16:46 – Obora – Skalice, 13 minutes, and on by Lhota Rapotina to Boskovice and Sušilova ZŠ II (the real bus ends at Skalice).',
     row(BO + 'Sušilova ZŠ II', OBH, [5], own=True), row(OBH, SK, [8], own=True), row(SK, DZ, [11], own=True),
     row(DZ, BO + 'Sušilova ZŠ II', [14], plus=(['Lhota Rapotina, točna', BO + 'Mánesova', BOAS, BO + 'Sušilova ZŠ II'], 15), core_to=SK, own=True)),
 sim('250 + 258', 480, THRU + ' Boskovice, Sušilova ZŠ II 12:40 as 250 to Skalice, on at 12:56 as 258 to Obora Hutě and back at 13:11 '
     'through Lhota Rapotina to the Boskovice bus station (13:34); then empty to Sušilova. 1 bus.',
     run('250', 172), run('258', 81, timed=False), run('258', 82), e(BOAS, S(BO + 'Sušilova ZŠ II', '250'), 4, 'empty, no stops on the way (about 4 minutes across the town)')))

CUR = '259'; UJ, DN = 'Újezd u Boskovic', 'Doubravice, náměstí'
line(CUR, [BOAS, UJ, DN],
 'Boskovice – Podhradí – Újezd u Boskovic: Boskovice 12:10, 13:40, 16:10, 17:10, 18:10, Újezd 12:52, 13:57, 16:27, 17:27, 18:27; once to Doubravice through '
 'the quarry (14:40, back 15:16). The 18:10 round runs on as 250 and 258 to Obora.',
 sim('259', 480, 'Every 480, 1 bus: Boskovice, bus station 12:10, 13:40, 16:10, 17:10 – Podhradí – Újezd u Boskovic, 13 minutes; Újezd 12:52, 13:57, 16:27, 17:27 back, 13 minutes.',
     row(BOAS, UJ, [11, 9, 101, 17], own=True), row(UJ, BOAS, [12, 10, 102, 18], own=True)),
 sim('259 Doubravice', 480, 'Bus station – Újezd u Boskovic – lom – Doubravice, náměstí, the real 14:40, back 15:16. 1 bus.', rl(BOAS, DN, [47]), rl(DN, BOAS, [48])),
 sim('259 + 250 + 258', 480, THRU + ' Boskovice 18:10 as 259 to Újezd and back (18:40), on at 18:46 as 250 to Skalice and at once as 258 to '
     'Obora (19:05); then empty to Boskovice. 1 bus.',
     run('259', 19), run('259', 20), run('250', 68), run('258', 15, timed=False), e(S(OBR, '258'), BOAS, 19, 'empty, no stops on the way (19 minutes, as the way out)')))

CUR = '260'; SO, LIP2, NAB = 'Šošůvka, obecní úřad', 'Lipovec, točna', 'Šošůvka, Na bráně'
line(CUR, [BOAS, 'Ludíkov', SLO, SO, LIP2],
 'Boskovice – Valchov – Ludíkov – Sloup – Šošůvka every 90 minutes; once on to Lipovec (14:44, back 15:38). Simplified on 22 Dec: the real buses leave Boskovice at :34 (13:34, 15:34, '
 '16:34, and the 17:34 going home); before, three departures each way were typed one by one and turned a stop short of Na bráně.',
 sim('260', 90, 'Every 90, 1 bus: Boskovice, bus station 12:04, 13:34, 15:04, 16:34, 18:04, 19:34 – Ludíkov – Sloup – Šošůvka, Na bráně, 35 minutes; Na bráně 12:56, 14:26, 15:56, 17:26, 18:56 '
     'back, 34 minutes.', iv(BOAS, NAB, '13:34', 9, core_to=SLO, notvia=[LIP2]), iv(NAB, BOAS, '12:56', 12, knot=SLO, notvia=[LIP2])),
 sim('260 Lipovec', 480, 'Bus station – Sloup – Šošůvka – Holštejn – Lipovec, točna, the real 14:44, back 15:38. 1 bus.', rl(BOAS, LIP2, [11]), rl(LIP2, BOAS, [16])))

CUR = '262'; KO, BSK = 'Kořenec, točna', 'Benešov, škola'
line(CUR, [BOAS, 'Benešov', KO],
 'Boskovice – Vratíkov – Okrouhlá – Benešov – Kořenec, once an hour, and one more round at school time. Simplified: the real buses leave Boskovice at :15 (also 13:35 and 14:47) '
 'and Kořenec at uneven minutes; before 22 Dec this was three Simutrans lines, one for each bus.',
 sim('262', 60, 'Every 60, 2 buses: Boskovice, bus station :15 – Benešov, škola – Kořenec, točna, 36 minutes; Kořenec :12 back the same way, 31 minutes. Really the trips from 14:47 on '
     'skip Benešov, škola.', iv(BOAS, KO, '12:15', 87), iv(KO, BOAS, '12:12', 88)),
 sim('262 Kořenec', 480, 'Every 480, 1 bus: Boskovice, bus station 13:35 – Benešov, škola – Kořenec, točna, 36 minutes; back 14:52, 33 minutes.',
     row(BOAS, KO, [87], own=True), row(KO, BOAS, [90], own=True)))

CUR = '961'; PRO, PJ, VEL = 'Protivanov', 'Prostějov, autobusové stanoviště', 'Velenov'
line(CUR, [BOAS, 'Žďárná', 'Benešov', PRO, PJ],
 'Boskovice – Velenov – Žďárná – Protivanov every two hours, by turns by Benešov and Buková and by the Protivanov camp (tábor Metra); once a day on to Plumlov and Prostějov, and two short '
 'rounds to Velenov. Simplified: the real buses run at uneven times, and some turn at Velenov or Buková. Licence 780961 is on the Prostějovsko sheet as two lines, each every four hours: '
 '961 Boskovice, from Prostějov 12:45 and 16:45, from Boskovice 15:00 and 19:00 by tábor Metra; 961 Benešov, from Prostějov 14:45 and 18:45, from Boskovice 13:00 and 17:00 by Benešov and Buková, for the real 17:10.',
 sim('961', 240, 'Every 240, 1 bus: Boskovice, bus station 14:15 and 18:15 by Benešov and Buková to Protivanov, 46 minutes; Protivanov 15:10 and 19:10 back the same way, 51 minutes; Boskovice 12:10 and '
     '16:10 by tábor Metra, 36 minutes; Protivanov 13:10 and 17:10 back the same way, 44 minutes. Really the 14:15 turns at Buková.',
     iv(BOAS, PRO, '14:15', 9, core_to='Žďárná', notvia=[PJ]), iv(PRO, BOAS, '15:10', 18, notvia=[PJ]),
     iv(BOAS, PRO, '16:10', 19, core_to='Žďárná', notvia=[PJ]), iv(PRO, BOAS, '17:10', 22, notvia=[PJ])),
 sim('961 Velenov', 480, 'Every 480, 1 bus: Boskovice, bus station 13:10 and 14:09 – Valchov – Velenov, 15 minutes; back 13:29 and 14:24, 16 minutes.',
     row(BOAS, VEL, [13, 101], own=True), row(VEL, BOAS, [16, 102], lay=0, core_to=BO17, own=True)),
 sim('961 Prostějov', 480, 'Every 480, 1 bus: Boskovice, bus station 15:10 – Protivanov – Plumlov – Prostějov, 98 minutes; back 17:35, 79 minutes.',
     row(BOAS, PJ, [17], own=True), row(PJ, BOAS, [24], own=True)))

# ------------------------------------------------------------------------------------------------ Letovice
CUR = '271'; KOC, TY, VOZ = 'Letovice, Kochov', 'Letovice, Tyršova parkoviště', 'Velké Opatovice, závod'
KS = trip(25)['S']; BB = trip(17); LNA = 'Letovice, náměstí'       # back: Kochov - náměstí as the 14:59, then by Babolky as the 12:47 from u školy
KBS = KS[:KS.index(LNA)] + BB['S'][BB['S'].index(LNA):]; KBT = tat(trip(25), LNA) - trip(25)['dep'] + BB['arr'] - tat(BB, LNA)
line(CUR, [KOC, LET, 'Malá Roudka', VO],
 'Letovice – Chlum – Malá Roudka – Velké Opatovice on two roads: straight from Kochov every 90 minutes (line 271), and round by Bezděčí from Tyršova parkoviště three times in the '
 'afternoon (271 Tyršova). Simplified: the real buses run at uneven minutes and turn at five different places in Letovice; before 22 Dec this was two Simutrans lines, one for each '
 'bus, with 5 and 6 rows.',
 sim('271', 90, 'Every 90, 1 bus: Velké Opatovice, závod 13:12, 14:42, 16:12, 17:42, 19:12 – Chlum – Letovice – Kochov, 40 minutes; Kochov 12:26, 13:56, 15:26, 16:56, 18:26, 19:56 back by '
     'Babolky, 44 minutes.',
     leg(VOZ, KOC, knot=VO, knot_at=['13:14'], knot_rt=2, sp=24, lay=2, core_to='Letovice, Chlum'), leg(KOC, VOZ, knot=LET, knot_at=['12:42'], knot_rt=16, stops=KBS + [VOZ], rt=KBT + 2, lay=2, core_to='Letovice, Chlum')),
 sim('271 Tyršova', 480, 'Every 480, 1 bus: Velké Opatovice, bus station 13:06, 15:09, 17:06 – Bezděčí – Letovice, Tyršova parkoviště, 39 minutes; back 14:19, 16:10, 18:06, 41 minutes. Really only the '
     '15:09 and the 16:10 end and start at Tyršova parkoviště: the 13:06 goes on to Kochov and comes back from there at 14:08 (Letovice, náměstí 14:22), the 17:06 ends at the railway '
     'station, and the 18:06 starts at náměstí at 18:09 and ends at Chlum.',
     row(VO, TY, [26, 20, 30], core_to=LET, own=True), row(TY, VO, [27, 21, 31], knot='Letovice, náměstí', core_to='Letovice, Chlum', own=True)))

CUR = '272'; SLA = 'Slatina, U hasičárny'
line(CUR, [LETZ, LET, 'Deštná', 'Roubanina', VO],
 'Letovice – Deštná – Roubanina – Velké Opatovice, once an hour, and short trips Velké Opatovice – Slatina. Simplified: the real buses leave at :36 to :46 '
 'at both ends from 13:39 to 19:43, two of them by Roubanská and two by Březina; before 22 Dec this was two Simutrans lines, one for each bus, with 6 rows each.',
 sim('272', 60, 'Every 60, 2 buses: Velké Opatovice, bus station :39 – Slatina – Deštná – Letovice, u školy, 42 minutes; u školy :39 back by Roubanská and Březina, 51 '
     'minutes.', leg(VO, LETZ, 39, sp=18, lay=2), leg(LETZ, VO, 39, sp=17, lay=2)),
 sim('272 Slatina', 480, 'Every 480, 1 bus: Velké Opatovice, bus station 12:59, 15:01 and 18:34 – Slatina, U hasičárny, 10 minutes; back 13:10, 15:13 and 18:44, 10 minutes. The 15:13 is the real bus of 14:38 from Letovice at this '
     'stop; the 15:01 has no real bus.',
     row(VO, SLA, [12, 26], also=['15:01'], own=True), row(SLA, VO, [9, 21], also=['15:13'], lay=0, own=True)))

CUR = '273'; BZ, LN, BRC = 'Březová nad Svitavou, náměstí', 'Letovice, náměstí', 'Brněnec, Moravská Chrastová, pošta'
line(CUR, [LN, BRC, BZ],
 'Letovice – Stvolová – Brněnec – Březová nad Svitavou, once an hour. Simplified on 22 Dec: the real buses leave Letovice at :09 and Březová at :20 or :26; before, five departures '
 'each way were typed one by one. A few real trips skip the Brněnec and Březová railway stations or Slatinka in Letovice.',
 sim('273', 60, 'Every 60, 2 buses: Letovice, náměstí :09 – Stvolová – Brněnec – Březová nad Svitavou, 27 minutes; Březová :20 back, 28 minutes.',
     iv(LN, BZ, '12:09', 11, core_to=BRC), iv(BZ, LN, '12:20', 8)))

CUR = '274'; BH = 'Bohuňov, náves'
line(CUR, [LET, 'Křetín', BH],
 'Letovice – Křetín – Lazinov – Bohuňov, once an hour, and two more rounds in the afternoon. Simplified on 22 Dec: the real buses leave Letovice at :06, two of them only to Horní Poříčí; '
 'before, five departures each way were typed one by one.',
 sim('274', 60, 'Every 60, 1 bus: Letovice, railway station :06 – Křetín – Lazinov – Bohuňov, 29 minutes; Bohuňov :37 back, 22 minutes (the real buses mostly leave at :30).',
     iv(LET, BH, '12:06', 27, core_to='Horní Poříčí'), iv(BH, LET, '12:37', 28)),
 sim('274 Bohuňov', 480, 'Every 480, 1 bus: Letovice, railway station 14:36 and 18:36 – Křetín – Lazinov – Bohuňov, 29 minutes; Bohuňov 15:30 and 19:10 back, 22 minutes.',
     row(LET, BH, [17, 29], own=True), row(BH, LET, [26, 32], own=True)))

CUR = '275'; SU = 'Sulíkov'
line(CUR, [LET, SU, OLE],
 'Letovice – Vranová – Sulíkov – Olešnice, once an hour. Simplified: the 16:09 and the 18:09 from Letovice really turn at Sulíkov, the 15:22 from Olešnice '
 'leaves 14 minutes later than here, and nothing runs after 18:09; before 22 Dec this was two Simutrans lines, one for each bus.',
 sim('275', 60, 'Every 60, 2 buses: Letovice, railway station :09 – Sulíkov – Olešnice, 37 minutes; Olešnice :08 back, 35 minutes.',
     leg(LET, OLE, 9, sp=11, lay=2, core_to=SU), leg(OLE, LET, knot=SU, knot_at=[29], knot_rt=21, sp=16, lay=2)))

CUR = '276'; HL = 'Kunštát, Hluboké u Kunštátu'
line(CUR, [LET, 'Nýrov', KUN, HL],
 'Letovice – Nýrov – Kunštát and on round Sychotín and Touboř to Hluboké u Kunštátu, every 90 minutes. Simplified on 22 Dec: about half of the real trips turn at Kunštát; before, these '
 'were two lines with one and two departures each way. The 17:06 and the 18:06 from Letovice are buses going home to Kunštát.',
 sim('276', 90, 'Every 90, 1 bus: Letovice, railway station 12:06, 13:36, 15:06, 16:36, 18:06, 19:36 – Nýrov – Kunštát – Hluboké u Kunštátu, 29 minutes; Hluboké 12:42, 14:12, 15:42, 17:12, 18:42 back, '
     '34 minutes. This is the driving time: some real buses stand 7 to 20 minutes at Kunštát on the way, here the bus runs straight on.',
     iv(LET, HL, '12:06', 9, core_to=KUN, rt=29), leg(HL, LET, knot=KUN, knot_at=['12:53'], knot_rt=11, sp=14, rt=34, lay=2)))

CUR = '277'; KH = 'Kořenec, horní zastávka'
line(CUR, [LET, 'Vanovice', SEB, KH, HS],
 'Letovice – Vísky – Vanovice – Šebetov, and on round the castle to Kořenec or Horní Štěpánov: Letovice 13:06, 14:06, 15:06, 17:06, back '
 '12:58 from Horní Štěpánov, 13:40 from Šebetov, 15:24 from Kořenec. Two Šebetov buses come from Boskovice as 251 (card 251). The 15:06 to '
 'Šebetov is one of them going back.',
 sim('277 Kořenec', 480, 'Letovice – Vanovice – Šebetov – Kořenec, horní zastávka, 44 minutes, the real 14:06, back 15:24. 1 bus.', rl(LET, KH, [19]), rl(KH, LET, [20])),
 sim('277 Horní Štěpánov', 480, 'Every 480, 1 bus: Letovice 17:06 and 19:36 – Šebetov – Horní Štěpánov, točna, 48 minutes; back 12:58 and 18:00, 47 minutes. The 19:36 stands for the real '
     '12:09 from Šebetov (11:36 at Letovice), eight hours on; no real bus comes back at 18:00.', row(LET, HS, [25], also=['19:36'], own=True), row(HS, LET, [14], also=['18:00'], own=True)),
 sim('277 Šebetov', 480, 'Letovice – Vanovice – Šebetov, 29 minutes, the real 13:06, back 13:40 to Letovice, u školy. 1 bus.', rl(LET, SEB, [91]), rl(SEB, LETZ, [92])))

# ------------------------------------------------------------------------------------------------ Jevíčko
CUR = '290'; CE = 'Cetkovice'
line(CUR, [CE, 'Úsobrno, závod', JEV],
 'Cetkovice – Uhřice – Úsobrno – Jaroměřice – Jevíčko, once an hour. Simplified on 22 Dec: the real buses run hourly from 14:15 to 19:14, with short trips Cetkovice – Úsobrno before that; '
 'before, five departures each way were typed one by one.',
 sim('290', 60, 'Every 60, 2 buses: Cetkovice :14 – Uhřice – Úsobrno – Jaroměřice – Jevíčko, 28 minutes; Jevíčko :15 back, 29 minutes.',
     iv(CE, JEV, '12:14', 15, core_to='Úsobrno, závod'), iv(JEV, CE, '12:15', 14, knot='Úsobrno, závod')))

CUR = '291'
line(CUR, [JEV, 'Jaroměřice, náves', HS],
 'Jevíčko – Jaroměřice – Úsobrno – Horní Štěpánov: both afternoon rounds are run by through buses of 251 (card 251): the 12:15 / 12:57 bus '
 'goes on from Jevíčko at 13:27 as 251 to Boskovice and on to Brno, and the 14:35 / 15:02 one comes from Boskovice as 251 at 13:47 and goes back at 15:31 as '
 '251 to Boskovice.')

CUR = '245'; KUNI = 'Kunice'
line(CUR, [LYS, KUNI], 'Lysice – Lhota u Lysic – Kunice: Lysice 13:12, 15:12, 16:12, 18:17, Kunice 13:26, 15:26, 18:31. The 16:12 and the 18:17 really call at Lysice, škola, not at škola točna.',
 sim('245', 480, 'Every 480, 1 bus: Lysice, pohostinství 13:12, 15:12, 16:12, 18:17 – Záoboří – Lhota u Lysic – Kunice, 14 minutes; Kunice 13:26, 15:26, 16:28, 18:31 back, 12 minutes. No '
     'real bus comes back at 16:28.', row(LYS, KUNI, [10, 12, 14, 52]), row(KUNI, LYS, [11, 13, 51], also=['16:28'], lay=0)))

CUR = '313'; LYT, KUZ = 'Lysice, škola točna', 'Kuřim, železniční stanice'
line(CUR, [LYT, LYS, 'Býkovice', 'Lipůvka', KUZ],
 'Lysice – Býkovice – Brťov-Jeneč – Lipůvka – Kuřim, once an hour. Simplified on 22 Dec: the real buses keep :33 from Lysice and :30 from Kuřim all afternoon but for one hour; before, six '
 'departures each way were typed one by one. 235 + 313 is on card 235.',
 sim('313', 60, 'Every 60, 2 buses: Lysice, škola točna :33 – Býkovice – Lipůvka – Kuřim, railway station, 56 minutes; Kuřim :30 back, 53 minutes. At Kuřim the bus leaves a minute after it '
     'arrives, as the real one does. From 16:36 the real buses start and end at Lysice, pohostinství, one stop away.',
     iv(LYT, KUZ, '12:33', 17, knot=LYS), iv(KUZ, LYT, '12:30', 16, lay=1, core_to=LYS)))

CUR = '157'; VYS, HAB, BUK, AZ, KRT, RAC = 'Vyškov, autobusové nádraží', 'Habrůvka', 'Bukovinka', 'Adamov, železniční stanice', 'Křtiny, náměstí', 'Račice-Pístovice, Račice, točna'
line(CUR, [VYS, RAC, BUK, KRT, HAB, AZ],
 'Vyškov – Račice – Bukovinka – Křtiny – Habrůvka once an hour, Adamov – Křtiny – Bukovinka every 90 minutes, and three short trips Vyškov – Račice, točna. Simplified: the real '
 'buses leave Vyškov at :43 and Habrůvka at :40, but some turn at Račice, Křtiny or Bukovinka; before 22 Dec this was four Simutrans lines, one for each bus, with 4 to 8 rows each.',
 sim('157', 60, 'Every 60, 2 buses: Vyškov, bus station :43 – Račice – Bukovinka – Křtiny – Habrůvka, 43 minutes; Habrůvka :40 back, 42 minutes.',
     leg(VYS, HAB, 43, sp=19, lay=2, core_to='Račice-Pístovice, Račice', notvia=[RAC]), leg(HAB, VYS, 40, sp=120, lay=2, core_to=KRT)),
 sim('157 Račice', 480, 'Every 480, 1 bus: Vyškov, bus station 12:43, 14:05, 17:43 – Račice, točna, 17 minutes; back 13:05, 14:24, 18:03, 17 minutes.',
     row(VYS, RAC, [131, 13, 125]), row(RAC, VYS, [114, 22, 140])),
 sim('157 Adamov', 90, 'Every 90, 1 bus: Adamov, railway station 12:52, 14:22, 15:52, 17:22, 18:52 – Křtiny – Bukovinka, 33 minutes; Bukovinka 12:04, 13:34, 15:04, 16:34, 18:04, 19:34 back, '
     '30 minutes.', leg(AZ, BUK, '12:52', sp=118, lay=2, core_to=KRT), leg(BUK, AZ, '12:04', sp=17, lay=2, core_to=KRT, notvia=[VYS])))

CUR = '201'; ZID, JED = 'Brno, Židenice, nádraží', 'Jedovnice, garáže ČAD'
line(CUR, [ZID, 'Ochoz u Brna, obecní úřad', KRT, JED],
 'Brno, Židenice – Ochoz – Křtiny – Jedovnice every 30 minutes, and once an hour another bus as far as Křtiny. Simplified on 22 Dec: the real buses run every 30 minutes until 17:39 and then once an hour, '
 'with four more buses an hour to Křtiny from 14:25 to 16:54; before, half of the Jedovnice buses and the Křtiny ones were typed one by one. The 13:56 to Ochoz through Horníkova and the '
 '18:39 to Habrůvka are left off.'.replace('with four more buses an hour to Křtiny from 14:25 to 16:54', 'with two more buses an hour to Křtiny from 14:25 to 16:54'),
 sim('201', 30, 'Every 30, 4 buses: Brno, Židenice, nádraží :09 and :39 – Ochoz u Brna – Křtiny – Jedovnice, garáže ČAD, 51 minutes; Jedovnice :02 and :32 back, 48 minutes, a minute after the real '
     'buses.', iv(ZID, JED, '12:09', 31), iv(JED, ZID, '12:02', 40)),
 sim('201 Křtiny', 60, 'Every 60, 2 buses: Brno, Židenice, nádraží :25 – Ochoz u Brna – Křtiny, 40 minutes; Křtiny :07 back, 34 minutes.',
     iv(ZID, KRT, '12:25', 39, notvia=[JED, 'Habrůvka']), iv(KRT, ZID, '12:07', 50, notvia=[JED, 'Habrůvka'])))

CUR = '124'
line(CUR, ['Prosetín', OLE], 'Prosetín – Olešnice: every trip runs on from line 124 of Bystřice nad Pernštejnem and back, one bus. The through line '
     '124 + 849124 is on the Velkomeziříčsko · Bystřicko sheet.')

# ------------------------------------------------------------------------------------------------ base legs leave out the trips of the through lines
for L, x in LINES.items():
    for s_ in x['sim']:
        for g in s_['legs']:
            if g.get('claims') or g.get('untimed'): continue
            rd = g.get('knot', g['fr']); ct = g.get('core_to', g['to']); kr = g.get('knot_rt', 0); sk = set(g.get('skip', []))
            for (RL, sp, f, m) in RUNS:
                if RL not in g.get('lines', [L]): continue
                t = trip(sp, RL)
                if rd in t['S'] and ct in t['S'][t['S'].index(rd) + 1:]:
                    sk.add(hm(tat(t, rd) - kr))
            if sk: g['skip'] = sorted(sk)

import re as _re
for x in LINES.values():
    for s_ in x['sim']: s_['why'] = _re.sub(r'\s*\b\d+ bus(es)?\.(?=\s|$)', '', s_['why']).strip()
c['lines'] = LINES
c['unmodelled'] = {
 '124': 'Prosetín – Olešnice, five trips in the afternoon: on the Velkomeziříčsko · Bystřicko sheet (not on the site yet).',
 '232 Bousín': 'The village has two buses on this line in the afternoon (12:16 and 12:25); no typed line calls there.',}
c['coverage_exceptions'] = {
 'Brno, Horníkova': 'A Brno city stop on the 13:56 of 201 to Ochoz; Brno town buses serve it (Brno: buses).'}
c['owner_checks'] = [
 ['Coverage', 'Brno, Horníkova is left off the lines: a Brno city stop on the 13:56 of 201 to Ochoz, served by Brno town buses.',
  'Horníkova on 201 (the 13:56 to Ochoz and the 14:23 back, every 480) +1 bus.'],
 ['Other roads', 'These single trips have no bus on their own road; every stop of theirs has other buses. 157: Adamov 15:49 and Bukovinka 18:01 between Habrůvka and Výpustek, Adamov 18:55 on from Bukovinka to Račice. '
  '235: Blansko 14:23 and Černá Hora 15:33 by the industrial zone. 251: Rájec 16:53 and Šebetov 16:06 by Sudice, Semíč. 255: Letovice 13:34 by Tylex, jídelna. 257: Boskovice 13:40, Lysice 14:16, Olešnice 14:52 by '
  'Prosetín and Hodonín 16:23. 271: Malá Roudka 18:31 and Velké Opatovice 19:23 by Zádvoří. 273 (14:03), 274 (13:00, 14:00), 275 (14:06) and 276 (14:04) at Letovice, u školy. 290: Cetkovice 13:14 by Úsobrno, pila to Jevíčko. '
  '301: Brno 12:26 by Makov and Kuřim, TOS 14:22. 961: Boskovice 18:12 by Žďárná, horní zastávka.', 'a line every 480 for each of them, 1 bus each.'],
 ['152', 'Typed every 120 on two lines, so once an hour. Five of the 16 real trips are about 30 minutes from a slot: Blansko 14:00 and 19:00, Kuřim 16:00, 17:00 and 18:02.',
  'the real minutes, every 480 with six times each way, 3 buses instead of 2.'],
 ['157', 'Typed every 60 from Vyškov and every 90 from Adamov. Nine of the 31 real trips are more than 10 minutes from a slot: Křtiny 13:15 and 18:15 to Vyškov, the short '
  'hops Habrůvka 12:10 and Křtiny 14:15, Adamov 13:30, 14:55 and 16:55, and Bukovinka 14:36 and 15:36.', 'the real minutes, every 480 with five times each way, 5 buses instead of 4.'],
 ['201', 'Typed every 30 to Jedovnice, where the bus leaves a minute after the real one, and every 60 to Křtiny. The real 14:54, 15:54 and 16:54 to Křtiny are 15 minutes from a slot. After 18:09 the '
  'real buses run once an hour.', 'the real minute at Jedovnice (:01 and :31), 5 buses instead of 4 on that line.'],
 ['222', 'Typed every 60 on each of the two routes. The real loops by Horní Lhota leave at 13:03, 13:45, 14:49 and 19:36; the 14:17 from the south zone runs the loop the other way round and has no slot. The 13:45 and the 14:49 also call at Erbenova ZŠ, where 221 and 223 stop, and the 12:30 from Horní Lhota starts at Zborovce here. Five short trips are left off: from the poliklinika '
  '13:30 and 14:05, to Zborovce through the industrial zone 13:40, and to Starohraběcí huť and back 13:42 and 14:08.', 'only the line to Zborovce, 1 bus fewer; Horní Lhota then has no 222.'],
 ['223', 'Typed every 60, with the 15:05 to Klepačov on a line of its own. The real 13:41 from the bus station leaves 5 minutes after the slot, and the 18:01 and 19:01 from Obůrka leave 4 minutes '
  'before it.', 'without 223 Klepačov, 1 bus fewer; the 15:05 and the 15:15 back then have no slot.'],
 ['230', 'Typed every 60. Six of the 13 real trips are 16 to 29 minutes from a slot, among them Blansko 15:15 and 16:15 and Olomučany 14:50, 15:25 and 16:40.',
  'the real minutes, every 480 with seven times each way, the same 1 bus.'],
 ['231', 'Typed every 60 to Studnice and every 120 to Lipovec, točna. The real 13:29 from Studnice leaves 7 minutes after the slot, the 14:41 from Blansko really goes straight from Krásensko to Kulířov, and '
  'the 15:39 and the 16:15 to Lipovec, točna are 24 and 60 minutes from a bus to that stop (Lipovec itself has one 4 and 28 minutes later).', 'the real minutes to Studnice, every 480 with eight times each way, 4 buses instead of 3; or no 231 Rozstání, 1 bus fewer, and the village has no bus from Blansko.'],
 ['232', 'Typed every 60. The real 13:41 and the 18:41 from Vysočany leave 3 minutes before the slot; the short round to Ostrov u Macochy (15:10, back 15:31) is left off.',
  'the real minutes, every 480 with seven times each way, the same 2 buses.'],
 ['233', 'Typed every 60 to Benešov. The trips that really turn at Sloup, Němčice or Žďárná run on; the 15:11 to Němčice is 28 minutes from a slot.',
  'Benešov :37 instead of :22, 2 buses instead of 3; Žďárná, škola is then left at :47, 15 minutes after the real trips.'],
 ['234', 'Typed every 30 on two hourly lines. Six of the 33 real trips, the extra ones at school time, are 15 minutes from a slot: Blansko 14:10 and 14:40, Boskovice 13:38, 14:08, 14:38 and '
  '15:12. Out of Blansko the Svitavská road has 12 real departures and 8 typed ones; back it has as many as in reality.', 'every 30 on the Svitavská road, 2 buses more (6 instead of 4).'],
 ['235', 'Typed every 60. The real trips to and from Lomnice are on the slots; as every bus back goes by Lubě, it is at Černá Hora and Blansko 6 minutes later than most real '
  'ones. The short trips to Černá Hora (14:55, back 14:32 and 15:33) are about 30 minutes away, and the short runs '
  'between Lubě, Žernovník and Černá Hora at 15:53, 16:01 and 16:50 are left off.', 'the real minutes, every 480 with five times each way and a second line to Černá Hora, 5 buses instead of 3.'],
 ['240', 'Typed every 60. The slots at Rájec are within a minute of the real buses. From Sloup the real 14:19, 15:19 and 17:51 are 13 to 19 minutes from a slot, '
  'and the round Rájec 14:29 to Kuničky and back has none.', 'the real minutes, every 480 with seven times each way, 3 buses instead of 2.'],
 ['245', 'The 16:12 and the 18:17 from Lysice really call at Lysice, škola on the way out, here at Lysice, škola točna as the other two.', 'a line of its own for the two, 1 bus.'],
 ['250', 'Typed every 60 with 301 to Brno. More than 10 minutes from a slot: Černá Hora 12:05 and 14:09, Boskovice 15:55 and 19:54. The real short trips to Skalice and '
  'Černá Hora run on to Brno here. The real bus reaches the cemetery at 14:27 (from Skalice at 13:52); here it comes from Brno at 18:24. The 12:51 from Skalice and the 14:09 from Černá Hora call at Boskovice, Komenského; here only the 19:32 from Skalice does.',
  'the real minutes, every 480: the same through line with four times each way and two short lines of 250, 11 buses on this card instead of 5.'],
 ['251', 'Typed every 60, and every 120 from Rájec. From Jevíčko the bus leaves 4 to 8 minutes after the real one (:27 to :31). From Boskovice the hourly :48 leaves together with a '
  'through bus at 13:47 and 16:48. The real buses from Rájec at 15:53 and 17:53 are an hour from a '
  'slot, and the short trips Boskovice – Velké Opatovice (14:17, back 15:01) and Jevíčko – Velké Opatovice (16:12, 19:13) have none of their own.',
  'the hourly line on eight real times out of Boskovice, every 480, 3 buses instead of 2; or no 251 Rájec, 2 buses fewer, and no bus from Rájec to Šebetov and Jevíčko.'],
 ['254', 'Typed every 120 on four rows, so once an hour. The real 16:45 from Boskovice is 30 minutes from a slot. Letovice :43 is the real minute.',
  'two rows every 60 by the industrial zone, 2 buses instead of 1; Boskovice, STS then has no bus.'],
 ['255', 'Typed every 60. Three of the 14 real trips are more than 10 minutes from a slot: Boskovice 14:42 and Letovice 13:01 and 14:00.',
  'the real minutes, every 480 with seven times each way, 3 buses instead of 1.'],
 ['256', 'Typed every 60 by Sulíkov and every 120 by Rozseč. Boskovice :41 and Olešnice :13 are the real minutes but for the 15:26. The real 14:14 by Rozseč is an hour from a slot of that line and the 14:46 back 35 minutes, '
  'and the short trips Kunštát – Rozseč (13:46, back 14:04) are left off.', 'the real minutes, every 480 with seven times each way, the same 3 buses.'],
 ['257', 'Typed once an hour to Olešnice and every 90 minutes to Kozárov. The trips to and from Olešnice are within 10 minutes of a slot; the real 14:40 and 19:22 to Kozárov and the 12:39 and 15:59 '
  'back are 30 to 37 minutes from one. The 15:15 runs straight on at Hodonín, where the real bus stands until 16:57. The trips from Lysice, škola točna at 13:10 and 13:44 are left off.',
  'the real minutes, every 480 with five times each way, 7 buses instead of 5.'],
 ['260', 'Typed every 90. Six of the 11 real trips are more than 10 minutes from a slot: Boskovice 15:34 and 17:34, Šošůvka 14:51 and 16:53, and the short round Šošůvka 12:31 to Sloup and back at '
  '12:55.', 'every 60 at the real :34 from Boskovice, 2 buses instead of 1.'],
 ['262', 'Typed every 60, with one more round at 13:35. The real 14:47 from Boskovice and the 12:32, 17:37 and 18:52 from Kořenec are 20 to 28 minutes from a slot. The '
  'run Benešov 12:57 to Kořenec and back at 13:09 is left off.', 'the real minutes, every 480 with eight times each way, 4 buses instead of 2.'],
 ['265', 'One bus of three: the 13:16 and the 13:59 back. The other two (12:39 and 13:20, one of them back at 13:59) are left off.',
  'leave the line out, 1 bus fewer; Sebranice, ALPS then has 256 only.'],
 ['271', 'Typed every 90 on the straight road; the trips to Tyršova parkoviště are on real minutes. Six of the 16 real trips are more than 10 minutes from a slot, among them '
  'Velké Opatovice 14:18 and Letovice, Kochov 14:59 and 18:55.', 'the real minutes on the straight road, every 480 with four times each way, 3 buses instead of 1.'],
 ['272', 'Typed every 60. The real 13:46 from Letovice leaves 7 minutes after the slot, and the 12:09 from Velké Opatovice has none. The 13:39 from Velké Opatovice really '
  'ends at Tyršova parkoviště and the 14:38 back starts there. That 14:38 and the 11:39 from Letovice also call at Slatina, U hasičárny; here the buses from Letovice go by Slatina, náves and Březina.', 'the real minutes, every 480 with seven times each way, the same 2 buses.'],
 ['273', 'Typed every 60. The real 15:26 and 17:26 from Březová leave 6 minutes after the slot; the 12:50 has none.', 'the real minutes, every 480 with six times each way, the same 2 buses.'],
 ['274', 'Typed every 60, with two more rounds at 14:36 and 18:36. From Bohuňov the bus leaves 7 minutes after the real 16:30 and 17:30. The 19:40 to Horní Poříčí is 26 minutes from a slot.',
  'every 60 at the real :30 from Bohuňov, 2 buses instead of 1.'],
 ['275', 'Typed every 60. The real 15:22 from Olešnice leaves 14 minutes after the slot. The 16:09 and 18:09 from Letovice run on from Sulíkov to Olešnice.',
  'the real minutes, every 480 with six times each way, the same 2 buses.'],
 ['276', 'Typed every 90 to Hluboké. Letovice 12:06, 15:06 and 18:06 and, towards Letovice, Kunštát 14:23 and 17:23 are real minutes; eight of the 12 real trips are more than 10 minutes from a slot at '
  'their first stop.', 'the real minutes, every 480 with six times each way, 2 buses instead of 1.'],
 ['277', 'On 277 Horní Štěpánov the 19:36 from Letovice and the 18:00 back have no real bus; the 19:36 is there for the 12:09 from Šebetov, eight hours earlier.',
  'without the two, the same 1 bus.'],
 ['290', 'Typed every 60, exact from 14:15 to 19:14. The short round Cetkovice 14:45 to Úsobrno and back at 15:00 is left off.', 'the real minutes, every 480 with six times each way, the same 2 buses.'],
 ['301', 'Typed every 60 to Kunštát and every 120 to Olešnice. The real 15:43 and 17:43 from Kunštát and the 19:25 from Olešnice are 30 minutes or more from a slot; from Brno the 17:26, 18:26 and 19:26 leave '
  '10 minutes after one.', 'the real minutes to Kunštát, every 480 with eight times each way, 3 buses instead of 2.'],
 ['313', 'Typed every 60. All real trips are on the slots; no real bus leaves Lysice at 17:33 and 19:33 or Kuřim at 12:30 and 17:30.',
  'the real minutes, every 480 with six times each way, the same 2 buses.'],
 ['961', 'Typed every 240 on four rows, so every two hours. The real 19:10 from Boskovice and the 12:03 and 14:03 from Protivanov are about an '
  'hour from one, and the 12:25 from Benešov to Protivanov is left off.', 'without 961 Velenov, 1 bus fewer; every stop then still has a bus.']]
c['network_state'] = [['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable; no diversion version is valid on 15 Dec.']]
c['other_sheets'] = {'velkomeziricsko': dict(label='Velkomeziříčsko · Bystřicko', short='Velkomeziříčsko · Bystřicko sheet',
                                              schedule='../velkomeziricsko/data/derived/schedule.json')}
# Card texts after the 2-minute turns (19 Dec 2026): the bus counts and the same-minute turns the cards named
TXT2 = {
 ('254', '254 + 255'): [('back at once to the Letovice railway station', 'back to the Letovice railway station'), ('', ' At Třebětín the bus waits at least 2 minutes (the timetable turns it there at once), so the line takes two buses.')],
}
for (L_, sn_), reps_ in TXT2.items():
    o_ = LINES[L_] if sn_ is None else next(x for x in LINES[L_]['sim'] if x['name'] == sn_)
    k_ = 'note' if sn_ is None else 'why'
    for a_, b_ in reps_:
        if not a_: o_[k_] += b_; continue
        assert a_ in o_[k_], (L_, sn_, a_); o_[k_] = o_[k_].replace(a_, b_, 1)
# Turns (coordinator ruling, 19 Dec 2026): a turn is at least 2 minutes unless the terminus is a loop the bus runs through or the IDS JMK
# feed (28 Sep, the same trips on 15 Dec) shows the real bus making it. These departures turned in 0-1 minutes with no such evidence
# (scratch fixer2/turns.md): they wait at least 2 minutes and the line's bus count follows (05_schedule).
TURN2 = [
 ('254', '254 + 255', 1, 'Letovice, Třebětín')]
for L_, sn_, i_, fr_ in TURN2:
    g_ = next(x for x in LINES[L_]['sim'] if x['name'] == sn_)['legs'][i_]
    assert g_['fr'] == fr_ and not g_.get('untimed'), (L_, sn_, i_, g_['fr'])
    g_['lay'] = 2
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)     # no version history on the page (kb/rules/sheet-wording.md)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(ASSUMED, open(os.path.join(ROOT, 'data', 'derived', 'assumed_links.json'), 'w'), indent=0)
print('assumed links (no feed evidence):', ' '.join(f'{a}->{b}' for a, b in ASSUMED))
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'through trips:', len(RUNS))

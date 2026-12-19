"""The line designs of the Blanensko · Boskovicko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 and the 18 Dec 2026 joined-lines rule (timetable of Tue 15 Dec 2026); the reasoning is in
method-check-2026-12-18.md. Helpers as on the Mladá Boleslav sheet, plus run(): a leg that is one real trip of a through bus (IDS JMK GTFS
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
def chain(name, why, seq, untimed=(), back_rt=None):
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
    return sim(name, 480, why + assumed(seq), *legs)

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
 'From 15:03 every hour: bus station :03 – Sever – Zborovce :30, back at :31; typed on these real minutes. Before that the bus runs other '
 'loops (Horní Lhota 12:03, round the town 13:03 and 14:49, the south industrial zone 13:45 and 14:17), and short shift trips run 13:16 – '
 '14:52: three of them run on as 235 or 231 (cards 235 and 231), the others are off the pattern.',
 sim('222', 480, 'Bus station – Sever – Zborovce, 27 minutes, back at once, 24 minutes: the real 15:03 – 19:03 and 15:31 – 19:31.',
     rl(BAS, ZB, sp_at(BAS, ['15:03', '16:03', '17:03', '18:03', '19:03'])), rl(ZB, BAS, sp_at(ZB, ['15:31', '16:31', '17:31', '18:31', '19:31']), lay=1)))

CUR = '223'; KL, OB, TE = B + 'Klepačov, točna', B + 'Obůrka', B + 'Těchov'
line(CUR, [BAS, B + 'Sever', TE, OB, KL],
 'Rounds from the bus station through Sever, out to Těchov until 15:01 (bus station 12:36, 13:41, 14:37) and to Češkovice and Obůrka from '
 '16:36 (16:36, 17:36, 18:39); back to the bus station, where the bus stands about a quarter of an hour, and on to Klepačov, točna and back. '
 'One Simutrans line, each bus a Těchov round and later an Obůrka round. The 15:05 – 16:54 round the other way (Klepačov 15:15 to Těchov, '
 'back 16:01) is off the pattern.',
 sim('223', 480, 'One circuit on the real minutes: bus station 12:36, 13:41, 14:37 to Těchov, from Těchov 13:00, 14:05, 15:01 to the bus station '
     '(the stand) and on 13:36, 14:36, 15:36 to Klepačov, back 13:45, 14:45, 15:45; bus station 16:36, 17:36, 18:39 to Obůrka, from Obůrka 17:04, '
     '18:01, 19:01, on from the bus station 17:36, 18:36, 19:36 to Klepačov, back 17:45, 18:45, 19:45. The bus turns at Těchov and Klepačov in '
     'the same minute. The stand at the bus station is in the middle of the trip, so it is a timing point: typed real − 60 (no − 1).',
     rl(BAS, TE, [19, 21, 23]), rl(TE, BAS, [22, 24, 28]), rl(BAS, KL, [22, 24, 28], tp=True), rl(KL, BAS, [47, 45, 49]),
     rl(BAS, OB, [27, 31, 33]), rl(OB, BAS, [32, 34, 36]), rl(BAS, KL, [32, 34, 64], tp=True), rl(KL, BAS, [53, 35, 57])))

CUR = '226'; SM = B + 'Skalní Mlýn'
line(CUR, [BAS, SM], 'Two afternoon rounds to Skalní Mlýn: bus station 14:05 and 15:20, back 14:21 and 15:35.',
 sim('226', 480, 'Bus station – přehrada – Skalní Mlýn, 10 minutes, on the real minutes. 1 bus.', leg(BAS, SM, ['14:05', '15:20']), leg(SM, BAS, ['14:21', '15:35'])))

# ------------------------------------------------------------------------------------------------ Blansko – Kuřim (152) and Hořice (224)
CUR = '152'; KU, HO = 'Kuřim, železniční stanice', B + 'Hořice'
line(CUR, [KU, 'Lipůvka', BAS, HO],
 'Blansko – Lipůvka – Kuřim, about hourly at no fixed minute, three buses, each a Simutrans line on its own trips (IDS JMK vehicle blocks '
 'and next departures of the 28 Sep 2026 feed, the same trips on 15 Dec). Two of them run on from Kuřim as 224 to Hořice (14:34 → 14:36, '
 '15:29 → 15:36, vehicle blocks) and come back to Blansko, where they leave again as 152 for Kuřim (15:30, 16:20): the bus station is '
 'where 224 only arrives and 152 only leaves, and the feed has both 152 trips on to Kuřim and back (16:00, 17:00). The third bus is in '
 'from Kuřim at 15:04 and leaves again as 152 at 17:20 (feed). Its 15:11 to Němčice and back 16:42 as 233 (card 233) is inferred: the '
 'records pair 152 course 2 with 233 course 1 every day (buses 7E83683 and 7E71208, ' + REG + ') but not this trip; it is typed on this '
 'bus, Simutrans line 152 + 233 (apart the 233 round would need a bus of its own). Its 19:00 to Kuřim is assumed (the feed gives no bus for it; this one is at Blansko from 18:35).',
 chain('152 + 224', THRU + ' Blansko 13:30 to Kuřim, back 14:05, on at 14:36 as 224 to Hořice and back (15:13), then as 152 at 15:30 to '
       'Kuřim and back 16:00 (16:29). The round closes at the bus station.',
       [('152', 19), ('152', 22), ('224', 63), ('224', 66), ('152', 25), ('152', 28)]),
 chain('152 + 224 B', THRU + ' Blansko 12:30 to Kuřim, back 13:35, 14:30 to Kuřim, back 15:00, on at 15:36 as 224 to Hořice and back '
       '(16:13), then as 152 at 16:20 to Kuřim and back 17:00 (17:29). The round closes at the bus station.',
       [('152', 17), ('152', 20), ('152', 23), ('152', 26), ('224', 65), ('224', 68), ('152', 27), ('152', 30)]),
 chain('152 + 233', 'One bus on its real trips: Blansko 14:00 to Kuřim, back 14:35 (15:04), then as 233 15:11 to Němčice and back 16:05 (16:42), 17:20 to Kuřim, back 18:02 (18:35), 19:00 to Kuřim, '
       'back 20:30 (20:59). The round closes at the bus station.',
       [('152', 21), ('152', 24), ('233', 11), ('233', 16), ('152', 29), ('152', 32), ('152', 33), ('152', 34)]))
CUR = '224'
line(CUR, [BAS, HO], 'Blansko – Olešná – Hořice: bus station 12:36, 13:36, 14:36, 15:36, 17:06, 18:36, Hořice 13:00, 14:00, 15:00, 16:00, 17:30, '
     '19:00. The 14:36 and 15:36 are 152 buses from Kuřim (card 152); the 12:36 / 13:00 bus runs on as 222 and 235 (card 235).',
 sim('224', 480, 'Bus station – Olešná – Hořice, 12 minutes, the real 13:36, 17:06, 18:36 and back 14:00, 17:30, 19:00.',
     rl(BAS, HO, sp_at(BAS, ['13:36', '17:06', '18:36'])), rl(HO, BAS, sp_at(HO, ['14:00', '17:30', '19:00']))))


CUR = '230'; OL = 'Olomučany, točna'
line(CUR, [BAS, OL], 'Blansko – Olomučany, one bus, 10 minutes each way, at no repeating minute.',
 sim('230', 480, 'Bus station – Olomučany, točna on the real minutes: 13:40, 14:40, 15:15, 16:15, 17:43 and back 14:09, 14:50, 15:25, 16:40, 18:09. 1 bus.',
     rl(BAS, OL, [41, 31, 1, 49, 45]), rl(OL, BAS, [42, 32, 2, 50, 46])))

CUR = '231'; ST, KR, LIP, BAL, LSK = 'Studnice', 'Krasová', 'Lipovec, točna', 'Rozstání, křižovatka Baldovec', 'Lipovec, škola'
line(CUR, [BAS, 'Jedovnice, náměstí', KR, 'Lipovec', ST],
 'Blansko – Jedovnice – Krasová – Lipovec – Studnice, about hourly: Blansko 12:43, 13:43, 14:41, 14:43, 15:47, 16:43, 17:43, Studnice 12:22, '
 '13:29, 14:22, 15:20, 16:22, 18:22 (no 17:22). The trips take different roads (Rudice, Vilémovice and Krasová or not; the 14:43 through '
 'Rozstání village and Lipovec, točna; the 15:20 past Lipovec, škola; the 14:41 the short road by Kotvrdovice), so each of the four buses is '
 'a Simutrans line on its own trips (next departures of the 28 Sep 2026 feed; two links assumed: 12:22 from Studnice → 14:43, 14:22 → '
 '15:47). One line on the real minutes would need 3 buses but types those roads wrong and leaves Rozstání village and Lipovec, škola '
 'without a bus; it saves none once they get one. The 18:43 is the bus going home to Studnice. The 20:18 from Studnice is off the pattern (typed, '
 'it would come back at 12:18 with no real bus): the bus of the 16:43 goes back to Blansko without passengers. Lipovec, točna through Rozstání: 15:39, back '
 '17:32 (its own line); 16:15 off the pattern. Krasová: 14:19 (a 222 bus from Zborovce running on) and 15:17, back 15:19. Off the pattern '
 'also 13:13 to Kotvrdovice and 14:23 from Kotvrdovice.',
 *buses('231', [36, 57, 50, 47, 29, 44, 43, 52, 33, 48, 45, 40, 37], 'Bus station – Lažánky – Jedovnice – Lipovec – Studnice, about an '
       'hour; the buses take Rudice, Vilémovice, Krasová or Rozstání village as their own trips do.'),
 sim('231 Lipovec', 480, 'Bus station – Jedovnice – Rozstání – Lipovec, točna, the real 15:39, back 17:32 (the same bus).', rl(BAS, LIP, [71]), rl(LIP, BAS, [72])),
 sim('222 + 231', 480, THRU + ' Zborovce 14:10 as 222 to the bus station, on at 14:19 as 231 to Krasová (14:48), back from Krasová at 15:19 '
     'as 231, then empty to Zborovce (9 minutes, as the 222 from Zborovce).',
     run('222', 143), run('231', 121, timed=False), run('231', 122), e(BAS, S(ZB, '222'), 9, 'empty, no stops on the way')))

CUR = '232'; VY, DR, NI = 'Vysočany', 'Drahany', 'Niva, čekárna'
line(CUR, [BAS, 'Ostrov u Macochy, u rybníka', 'Holštejn', VY, DR],
 'Blansko – Ostrov u Macochy – Holštejn – Šošůvka – Vysočany: Blansko :40 (14:40 – 17:40), Vysočany 13:41, 15:44, 16:44, 18:41, one '
 'Simutrans line on these real minutes (by Holštejn). Approximate road: the 14:40 also calls at Ostrov u Macochy, léčebna, the 15:40 skips '
 'Holštejn. Other buses: to Niva (13:40, back 14:38), to Drahany (14:11; the 12:25 from Bousín comes back) and to Lipovec (13:40, back '
 '12:38 and 14:18), each its own line; to Ostrov (15:10, back 15:31) and the 12:40 to Vysočany are off the pattern (their stops are on the lines).',
 sim('232', 480, 'Bus station – Ostrov u Macochy – Holštejn – Šošůvka – Vysočany, 40 minutes, the real 14:40, 15:40, 16:40, 17:40 and back '
     '13:41, 15:44, 16:44, 18:41. Approximate road: 14:40 (also léčebna), 15:40 (not Holštejn).',
     rl(BAS, VY, [47, 43, 45, 49]), rl(VY, BAS, [52, 122, 54, 56])),
 sim('232 Niva', 480, 'Bus station – Ostrov u Macochy, léčebna – Vysočany – Niva, the real 13:40, back 14:38. 1 bus.', rl(BAS, NI, [1]), rl(NI, BAS, [4])),
 sim('232 Drahany', 480, 'Bus station – Vysočany – Otinoves – Drahany, the real 14:11 (49 minutes); back from Drahany as the 12:25 from Bousín runs. 1 bus.',
     rl(BAS, DR, [41]), rl(DR, BAS, [46])),
 sim('232 Lipovec', 480, 'Bus station – Ostrov u Macochy – Holštejn – Lipovec, the real 13:40 (32 minutes), back 14:18. 1 bus.',
     rl(BAS, 'Lipovec', [105]), rl('Lipovec', BAS, [106])))

CUR = '233'; ZS, SLO = 'Žďárná, škola', 'Sloup'
line(CUR, [BAS, B + 'Těchov', SLO, ZS],
 'Blansko – Těchov – Vavřinec – Sloup – Němčice – Žďárná: Blansko 13:39, 14:39, 16:39 to Žďárná, back 14:32, 15:32, 17:32, each bus a round '
 'trip. Blansko also leaves at :39 for Benešov (15:39, 18:39; back 13:23) and Sloup (17:39), and 14:35 to Sloup (back '
 '15:18): its stops are on this line, 262 and 961, so it is off the pattern. The 15:11 to Němčice and back 16:05 is typed on the 152 bus '
 'that is at Blansko 15:04 – 17:20 (card 152, Simutrans line 152 + 233): inferred, the records pair 152 course 2 with 233 course 1 every day but not this trip.',
 sim('233', 480, 'Bus station – Těchov – Sloup – Žďárná, škola, 46 minutes, the real 13:39, 14:39, 16:39 and back 14:32, 15:32, 17:32.',
     rl(BAS, ZS, [71, 121, 105]), rl(ZS, BAS, [72, 122, 106])))

CUR = '234'; LR = 'Lhota Rapotina'
line(CUR, [BAS, 'Rájec-Jestřebí, náměstí', LR, BOAS, BO17],
 'Blansko – Rájec-Jestřebí – Doubravice – Boskovice: every 30 minutes 12:25 – 16:55 from Blansko, then 17:25, 18:25; from Boskovice every '
 '15 to 30 minutes 12:53 – 16:23, then 17:27, 18:53. Three Simutrans lines typed on the real minutes, read at the Boskovice bus station '
 '(the trips that start or end at 17. listopadu or the hospital are typed from or to the bus station; 17. listopadu and the hospital are on '
 'lines 250, 253, 254, 255): the hourly :25 by the poliklinika (13:23 – 16:25, back :27 13:27 – 16:27); the :55 (12:55 – 16:55, back '
 ':57 12:57 – 15:57 and 17:27); the school and evening buses (14:10, 14:40, 17:25, 18:25, back 14:12, 14:17, 14:42, 18:57). Off the '
 'pattern: Boskovice 13:38 (its bus goes on as the 14:32 to Rájec), the Rájec-Jestřebí shorts, Blansko 12:25.',
 sim('234', 480, 'Blansko – poliklinika – Rájec-Jestřebí – Doubravice – Boskovice, bus station, 37 minutes, the real 13:23, 14:25, 15:25, '
     '16:25 and back 14:17, 14:27, 15:27, 18:57.',
     rl(BAS, BOAS, [16, 88, 148, 118]), rl(BOAS, BAS, [19, 33, 145, 155])),
 sim('234 B', 480, 'Blansko – Svitavská – Rájec-Jestřebí – Doubravice – Boskovice, bus station, 35 minutes, the real 14:55 and 17:25 and back '
     '14:12 and 16:27.', rl(BAS, BOAS, [116, 156]), rl(BOAS, BAS, [113, 147])),
 sim('234 C', 480, 'The same road, the real 12:55, 13:55, 14:10, 14:40, 15:55, 16:55, 18:25 and back 12:57, 13:27, 13:57, 14:42, 14:57, '
     '15:57, 17:27.', rl(BAS, BOAS, [144, 154, 112, 146, 32, 82, 104]), rl(BOAS, BAS, [109, 17, 143, 115, 153, 23, 105])))

CUR = '235'; LO, LOS = 'Lomnice, náměstí', 'Lomnice, škola'
line(CUR, [BAS, RAJ, CH, LO],
 'Blansko – Rájec-Jestřebí – Černá Hora – Žernovník – Lomnice: Blansko 14:25, 15:25, 16:25, 18:25, Lomnice 14:36 (from škola), 15:36, 16:36, '
 '18:30. The 18:25 is the bus that stays at Lomnice. The 14:36 is the bus of the through line 224 + 222 + 235, the 17:25 runs only to '
 'Žernovník and on as 313. Short trips to Černá Hora, Na Škrku and Lubě are off the pattern.',
 *buses('235', [18, 20, 66, 23, 29, 67], 'Bus station – Rájec-Jestřebí – Černá Hora – Žernovník – Lomnice, about an hour (16:25 and 18:30 '
       'by Lubě).'),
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
 'Rájec-Jestřebí – Kuničky – Karolín – Petrovice – Sloup, two buses, each a Simutrans line on its own trips (next departures of the 28 Sep 2026 '
 'feed): Rájec 13:44, 14:46, 15:46, 16:44, 17:44, Sloup 13:36, 14:19, 15:19, 16:41, 17:51, and the Kuničky round 14:29 / 15:00.',
 *buses('240', [23, 28, 27, 32, 31, 36, 24, 25, 30, 29, 34, 33], 'Railway station – Petrovice – Žďár – Sloup, 27 to 40 minutes; Kuničky and '
       'Karolín only where the bus\'s own trip goes.'))

CUR = '250'; HR = BO + 'hřbitov'; KTE = 'Kuřim, TE'
line(CUR, [BRNO, CH, SK, BOAS, KOS],
 'In the afternoon every 250 between Černá Hora and Boskovice runs on from or to a 301 bus to Brno (IDS JMK vehicle blocks, the same trips '
 'on 15 Dec): Černá Hora about :39 towards Boskovice and :52 towards Brno. Each real bus is one Simutrans line on its real minutes, from the '
 'blocks and the buses\' next departures: B1 to B8 below (the 16:09 is on card 251). Short trips Skalice – Boskovice (13:52 is B4\'s, '
 '18:46 is on card 259, 19:54) and the 19:32 from Skalice are off the pattern.',
 sim('250 + 301 B1', 480, THRU + ' Skalice 12:51 as 250 round the Kosmonautů loop (13:17), on as 250 to Černá Hora and at 13:55 as 301 to Brno '
     '(14:22); from there at 15:46 as 301 to Bystré (17:36), back at 18:00 to Brno (19:32): the bus\'s next departures in the feed (301/70 → '
     '301/81 → 301/114). Then empty to Skalice (about an hour).',
     run('250', 301), run('250', 304, timed=False), run('301', 70), run('301', 81), run('301', 114), e(BRNO, SK, 62, 'empty, no stops on the way')),
 sim('250 + 301 B2', 480, THRU + ' Kosmonautů 14:17 as 250 to Černá Hora, on at 14:55 as 301 to Brno (15:22); back at 16:01 as 301 to Černá Hora, '
     'on at 16:39 as 250 to Kosmonautů (17:16) and at 17:18 as 250 to the bus station (17:26); then empty to Kosmonautů.',
     run('250', 66), run('301', 602), run('301', 601), run('250', 63, timed=False), run('250', 70, lay=0),
     e(BOAS, KOS, 6, 'empty, no stops on the way')),
 sim('301 + 250 B3', 480, THRU + ' Brno 14:06 as 301 to Černá Hora, on at 14:39 as 250 to Kosmonautů (15:19); then empty to Brno.',
     run('301', 303), run('250', 103), e(KOS, BRNO, 63, 'empty, no stops on the way')),
 sim('250 + 301 B4', 480, THRU + ' Skalice 13:52 as 250 to the Boskovice cemetery (14:27), from there at 15:04 round the Kosmonautů loop to '
     'Černá Hora and on at 15:55 as 301 to Brno (16:22); back at 17:06 as 301, on at 17:39 as 250 to Kosmonautů and at once as 250 back to '
     'Černá Hora (18:52), at 19:39 to Boskovice, 17. listopadu (20:04); then empty to Skalice. The cemetery and Svatopluka Čecha have no other bus.',
     run('250', 11), run('250', 12), run('301', 374), run('301', 373), run('250', 21, timed=False), run('250', 24, timed=False),
     run('250', 13), e(BO17, SK, 13, 'empty, no stops on the way')),
 sim('301 + 250 B5', 480, THRU + ' Brno 15:01 as 301 to Černá Hora, on at 15:39 as 250 to Kosmonautů and at once back to Černá Hora, on at 16:55 '
     'as 301 to Brno (17:22). The round closes at Brno.',
     run('301', 73), run('250', 303, timed=False), run('250', 306, timed=False), run('301', 100)),
 sim('301 + 250 B6', 480, THRU + ' Brno 13:41 as 301 to Černá Hora, on at 14:09 as 250 to Boskovice, 17. listopadu (14:35); then empty to Brno '
     '(54 minutes, as the way out).', run('301', 341), run('250', 121, timed=False), e(BO17, BRNO, 54, 'empty, no stops on the way')),
 sim('250 + 301 B7', 480, THRU + ' Boskovice bus station 15:55 as 250 to Černá Hora, on at 16:25 as 301 to Brno (16:52); then empty to Boskovice '
     '(52 minutes). The real bus goes on at 17:26 as 301 to Kunštát (feed); taking that trip here saves no bus: the 301 Kunštát line '
     'then needs 3 buses with the 17:43 back left off, or 4 balanced with the 16:31, against 3 now.', run('250', 104), run('301', 306), e(BRNO, BOAS, 52, 'empty, no stops on the way')),
 sim('250 + 301 B8', 480, THRU + ' Boskovice, 17. listopadu 16:50 as 250 to Černá Hora, on at 17:25 as 301 to Kuřim, TE (17:43); from there at '
     '18:11 as 301 to Černá Hora, on at 18:39 as 250 to Kosmonautů and at once to Skalice (19:32); then empty to 17. listopadu.',
     run('250', 106), run('301', 308), run('301', 307), run('250', 105), run('250', 108, timed=False),
     e(SK, BO17, 12, 'empty, no stops on the way')))

CUR = '301'; OLE, BY = 'Olešnice, náměstí', 'Bystré, městský úřad'
line(CUR, [BRNO, CH, LYS, KUN, OLE, BY],
 'Brno, Královo Pole – Lipůvka – Černá Hora – Lysice – Kunštát, on to Olešnice or Bystré. To Kunštát hourly at :16 until 16:16, then 16:31, '
 '17:26, 17:46, 18:26; from Kunštát :13 until 15:13, then :43. Here typed on the real minutes; the 16:31 and 17:46 are the buses going home '
 'to Kunštát (6 come back from there, 8 go out). Olešnice: 14:46, 16:46, 18:01, back 14:25, 15:53, 19:25 (the 18:56 goes home), one '
 'line on these real minutes. Bystré: 13:56 and back 16:20 (one bus); the 15:46 and back 18:00 are the bus of the 250 + 301 B1 line (card '
 '250). The short trips to Černá Hora run on as 250 (card 250); Lysice 14:31 and 14:35 run on as 257 '
 '(cards 257 and 251).',
 sim('301', 480, 'Brno, Královo Pole – Černá Hora – Lysice – Kunštát, 50 minutes, on the real minutes. 4 buses.',
     rl(BRNO, KUN, [51, 63, 75, 87, 305, 105], notvia=[OLE]), rl(KUN, BRNO, [66, 76, 86, 92, 102, 110], notvia=[OLE])),
 sim('301 Olešnice', 480, 'Brno, Královo Pole – Černá Hora – Lysice – Kunštát – Makov – Olešnice, 73 minutes, back 67, the real 14:46, '
     '16:46, 18:01 and back 14:25, 15:53, 19:25. Approximate road: the 15:53 by Makov and Sychotín, Grafitárna (not Makov, hájenka) and '
     'not past Zbraslavec, závod Best; the 19:25 not past závod Best.', rl(BRNO, OLE, [69, 91, 101]), rl(OLE, BRNO, [82, 98, 118])),
 sim('301 Rovečné', 480, 'Brno, Královo Pole – Kunštát – Velké Tresné, závod – Rovečné, the real 11:26 and back 13:11 (repeats 19:26 / 21:11). '
     'The factory stop at Velké Tresné has no other bus. 1 bus.', rl(BRNO, 'Rovečné', [43]), rl('Rovečné', BRNO, [72])),
 *buses('301', [57, 106], 'Brno, Královo Pole – Kunštát – Velké Tresné – Rovečné – Bystré, about 100 minutes.',
         names=['301 Bystré']))

# ------------------------------------------------------------------------------------------------ Boskovice
CUR = '251'; SEB = 'Šebetov'
line(CUR, [BOAS, SEB, VO, JEV],
 'Boskovice – Šebetov – Velké Opatovice – Jevíčko, hourly (Boskovice :48, Jevíčko :27), three of the hours run by through buses: Jevíčko 13:27 '
 '(from Horní Štěpánov, on to Lysice and Brno), Boskovice 13:47 (on to Horní Štěpánov) and 16:48 (from Brno; the same bus). The rest of the '
 'hourly trips are one Simutrans line on their real minutes (Boskovice 12:48, 15:47, 17:48, Jevíčko 12:27, 14:27, 17:27). The 14:50 goes '
 'round by Sudice and Velké Opatovice: its bus is the 13:57 from Jevíčko (by Uhřice and Cetkovice), one line of the two trips (the feed\'s '
 'next departure). Two short buses to Šebetov run on as 277. From 14:53 a bus an hour comes from Rájec-Jestřebí (:53) through Boskovice to '
 'Jevíčko or Velké Opatovice; with the Velké Opatovice shorts it is off the pattern (its stops are on 234 and this line). Off the pattern '
 'also Jevíčko 18:27 (typed, it would need a third bus; its stops are on the line); the 15:31 is the Horní Štěpánov bus coming back (line 251 + 291).',
 sim('251', 480, 'Boskovice, bus station – Knínice – Šebetov – Velké Opatovice – Jevíčko, 45 minutes, back 42, the real 12:48, 15:47, 17:48 '
     'and back 12:27, 14:27, 17:27.', rl(BOAS, JEV, [77, 95, 1]), rl(JEV, BOAS, [84, 64, 70])),
 chain('251 B', 'One bus on its real trips: Jevíčko 13:57 by Uhřice, Cetkovice and Sudice to Boskovice (14:47), 14:50 back by Sudice and '
       'Velké Opatovice to Jevíčko (15:30). The round closes at Jevíčko.', [('251', 78), ('251', 87)]),
 sim('291 + 251 + 257 + 301 + 250 + 251', 480, THRU + ' One DOPAZ bus all afternoon: Jevíčko 12:15 as 291 to Horní Štěpánov and back '
     '(13:25), on at 13:27 as 251 to Boskovice, at 14:09 as 257 to Lysice and at 14:35 as 301 to Brno, Královo Pole (15:12); from there at '
     '15:31 as 301 to Černá Hora, on at 16:09 as 250 to the Boskovice bus station and at 16:48 as 251 to Jevíčko (17:33). The 19 minutes at Brno '
     'join two vehicle blocks: both 301 trips are DOPAZ\'s own licence 729301 (6 trips a day), and the round closes at Jevíčko with no empty run.',
     run('291', 5), run('291', 8), run('251', 4), run('257', 91, timed=False), run('301', 344, timed=False),
     run('301', 343), run('250', 123, timed=False), run('251', 3)),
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
 'Boskovice – Chrudichromy – Letovice, about hourly: Boskovice 14:10, 14:43, 15:48, 16:45, 17:43, 18:13, Letovice railway station about :43. '
 'Two buses run the Letovice trips, each a Simutrans line on its own trips (one also to Třebětín); the other Třebětín buses are their own lines; the 17:43 to Meziříčko and 18:39 back are off the pattern. The 13:40 from Sušilova ZŠ II to Třebětín and back from Třebětín at 14:23 run on as 255 to '
 'Boskovice (its own line); that bus then runs 255 at 15:06 to Letovice, which stays on 255 (taking it would leave 255 a bus short '
 'at Letovice). The 14:10, 15:44 and 16:45 go by STS.',
 chain('254', 'One bus on its real trips (next departures of the 28 Sep 2026 feed): Letovice, railway station 12:43 to Boskovice, '
       '17. listopadu (13:13), 14:10 by STS to Letovice (14:35), back 14:43 to the Boskovice bus station (15:10); then empty to Letovice.',
       [('254', 26), ('254', 401), ('254', 402)], back_rt=25),
 sim('254 Třebětín', 480, 'Boskovice – Chrudichromy – Letovice – Meziříčko – Třebětín, about 40 minutes, the real 12:42 and 15:48 (from the bus '
     'station), back 13:24 and 16:17.', rl(BOAS, TR, [37, 29]), rl(TR, BOAS, [32, 44])),
 chain('254 Třebětín B', 'One bus: Boskovice, 17. listopadu 14:43 to Třebětín (15:23), back at once to the Letovice railway station (15:29), '
       '15:44 by STS to Boskovice, 17. listopadu (16:12), 16:45 by STS to Letovice (17:10), 17:43 to the Boskovice bus station (18:10) and '
       '18:13 from 17. listopadu to Letovice (18:40); then empty to 17. listopadu.',
       [('254', 35), ('254', 40), ('254', 42), ('254', 39), ('254', 46), ('254', 43)], back_rt=27),
 sim('254 + 255', 480, THRU + ' Boskovice, Sušilova ZŠ II 13:40 as 254 to Třebětín (14:23), back at once to the Letovice railway station and on at '
     '14:30 as 255 through Svitávka to Boskovice, 17. listopadu (14:57); then empty to Sušilova. 1 bus.',
     run('254', 31), run('254', 36, lay=0), run('255', 34), e(BO17, S(BO + 'Sušilova ZŠ II'), 4, 'empty, no stops on the way (about 4 minutes across the town)')))

CUR = '255'
line(CUR, [BO17, BOAS, 'Svitávka, náměstí', LET],
 'Boskovice – Svitávka – Letovice: Boskovice 13:06, 14:06, 14:42, 15:06, 16:06, 17:11, Letovice 13:34, 14:00, 15:23, 16:33, 17:23, 18:23. The '
 '14:30 from Letovice is the 254 bus from Třebětín (card 254); the 13:01 is off the pattern. One 255 bus also runs 275 on 6 of 14 '
 'workdays (bus 2BN8433 on 255 course 1 and 275 course 1, ' + REG + '); the lines stay apart.',
 *buses('255', [7, 103, 53, 5, 37, 11, 6, 24, 104, 12, 8, 14], 'Boskovice – Svitávka – Letovice, railway station, 22 to 27 minutes.'))

CUR = '256'; RH = 'Rozseč nad Kunštátem, hájenka'
line(CUR, [BO17, SK, KUN, OLE],
 'Boskovice – Skalice – Sebranice – Kunštát – Sulíkov – Olešnice, two roads, each a Simutrans line on its real minutes: by Petrov and Sulíkov '
 'Boskovice 13:41, 14:41, 15:41, 16:41, 18:41 and Olešnice 13:13, 14:13, 15:26, 16:13, 17:13 (the 13:41 also calls at Sebranice, ALPS, as '
 'the trips back do); by Louka, Rozseč and Makov Boskovice 15:11 and Olešnice 14:46. Boskovice 14:14 and 17:45 (also by Rozseč), short trips '
 'Boskovice – Kunštát and the Kunštát – Rozseč shuttle are off the pattern. Every 265 stop is on this line.',
 sim('256', 480, 'Boskovice, 17. listopadu – Skalice – Kunštát – Petrov – Sulíkov – Olešnice, 59 minutes, back 61, the real 13:41, 14:41, '
     '15:41, 16:41, 18:41 and back 13:13, 14:13, 15:26, 16:13, 17:13. Approximate road: the 13:41 also calls at Sebranice, ALPS.',
     rl(BO17, OLE, [83, 157, 5, 37, 115]), rl(OLE, BO17, [84, 6, 38, 86, 162])),
 sim('256 Rozseč', 480, 'Boskovice, 17. listopadu – Kunštát – Makov – Rozseč – Louka – Olešnice, the real 15:11, back 14:46.',
     rl(BO17, OLE, [91]), rl(OLE, BO17, [158])))

CUR = '265'
line(CUR, [BO17, 'Sebranice, ALPS'], 'Boskovice – Sebranice, ALPS (the factory), early afternoon only: 12:39, 13:16, 13:20, back 13:59 twice. Every stop is on 256.')

CUR = '257'; KOZ, HOD = 'Kozárov', 'Hodonín u Kunštátu'
line(CUR, [BOAS, SK, LYS, KOZ, HOD, OLE],
 'Boskovice – Skalice – Lysice, then either through Štěchov to Kozárov or round Brumov to Hodonín u Kunštátu and Olešnice. Short trips Boskovice '
 '– Lysice and Lysice – Kozárov or Olešnice are off the pattern; two are through buses with 301 (card 251 and the 301 + 257 line here).',
 *buses('257', [311, 307, 15, 14, 312, 308, 61, 109, 65, 13, 106, 128, 26, 16, 130, 24, 63, 131], 'Boskovice – Skalice – Lysice, on to Kozárov '
       'or round Brumov to Hodonín u Kunštátu and Olešnice; by Voděrady and Drnovice or by Krhov, Pohodlí and Lysice, výzkum as its own trips go.'),
 sim('301 + 257', 480, THRU + ' Brno, Královo Pole 14:31 as 301 to Lysice, on at 15:19 as 257 to Boskovice, 17. listopadu (15:48); then empty '
     'to Brno. 1 bus.', run('301', 67), run('257', 186, timed=False), e(BO17, BRNO, 77, 'empty, no stops on the way (77 minutes, as the way out)')))

CUR = '258'; OBH, OBR, DZ = 'Obora, Hutě', 'Obora', 'Doubravice, železniční stanice'
line(CUR, [SK, OBH, OBR, DZ],
 'One bus shuttles from Skalice nad Svitavou station to Obora, Obora Hutě and the Doubravice station. Two trips are through buses from 250: '
 '12:56 to Obora Hutě (back to Boskovice 13:11) and 18:55 to Obora.',
 sim('258', 480, 'The real afternoon of the bus from 14:58 to 18:01 as one circuit: Obora Hutě, Obora, Doubravice station, Obora. 1 bus.',
     leg(SK, OBH, '14:58'), leg(OBH, SK, '15:11'), leg(SK, OBR, '15:29', notvia=[OBH]), leg(OBR, SK, '15:51', notvia=[OBH]),
     leg(SK, DZ, '16:27'), leg(DZ, SK, '16:46'), leg(SK, OBR, '17:39', notvia=[OBH]), leg(OBR, SK, '17:53', notvia=[OBH])),
 sim('250 + 258', 480, THRU + ' Boskovice, Sušilova ZŠ II 12:40 as 250 to Skalice, on at 12:56 as 258 to Obora Hutě and back at 13:11 '
     'through Lhota Rapotina to the Boskovice bus station (13:34); then empty to Sušilova. 1 bus.',
     run('250', 172), run('258', 81, timed=False), run('258', 82), e(BOAS, S(BO + 'Sušilova ZŠ II', '250'), 4, 'empty, no stops on the way (about 4 minutes across the town)')))

CUR = '259'; UJ, DN = 'Újezd u Boskovic', 'Doubravice, náměstí'
line(CUR, [BOAS, UJ, DN],
 'Boskovice – Podhradí – Újezd u Boskovic: Boskovice 13:40, 16:10, 17:10, 18:10, Újezd 13:57, 16:27, 17:27, 18:27; once to Doubravice through '
 'the quarry (14:40, back 15:16). The 18:10 round runs on as 250 and 258 to Obora.',
 sim('259', 480, 'Bus station – Podhradí – Újezd u Boskovic, 13 minutes, on the real minutes. 1 bus.', rl(BOAS, UJ, [11, 101, 17]), rl(UJ, BOAS, [12, 102, 18])),
 sim('259 Doubravice', 480, 'Bus station – Újezd u Boskovic – lom – Doubravice, náměstí, the real 14:40, back 15:16. 1 bus.', rl(BOAS, DN, [47]), rl(DN, BOAS, [48])),
 sim('259 + 250 + 258', 480, THRU + ' Boskovice 18:10 as 259 to Újezd and back (18:40), on at 18:46 as 250 to Skalice and at once as 258 to '
     'Obora (19:05); then empty to Boskovice. 1 bus.',
     run('259', 19), run('259', 20), run('250', 68), run('258', 15, timed=False), e(S(OBR, '258'), BOAS, 19, 'empty, no stops on the way (19 minutes, as the way out)')))

CUR = '260'; SO, LIP2 = 'Šošůvka, obecní úřad', 'Lipovec, točna'
line(CUR, [BOAS, 'Ludíkov', SLO, SO, LIP2],
 'Boskovice – Valchov – Ludíkov – Sloup – Šošůvka: Boskovice 13:34, 15:34, 16:34, 17:34, Šošůvka 13:01, 14:51, 16:53; once on to Lipovec '
 '(14:44, back 15:38). The 17:34 is the bus going home to Šošůvka.',
 sim('260', 480, 'Bus station – Ludíkov – Sloup – Šošůvka, 34 minutes, on the real minutes, read at Sloup. 2 buses.',
     rl(BOAS, SO, [9, 13, 15], core_to=SLO), rl(SO, BOAS, [12, 14, 18], knot=SLO)),
 sim('260 Lipovec', 480, 'Bus station – Sloup – Šošůvka – Holštejn – Lipovec, točna, the real 14:44, back 15:38. 1 bus.', rl(BOAS, LIP2, [11]), rl(LIP2, BOAS, [16])))

CUR = '262'; KO, BSK = 'Kořenec, točna', 'Benešov, škola'
line(CUR, [BOAS, 'Benešov', KO],
 'Boskovice – Vratíkov – Okrouhlá – Benešov – Kořenec, about hourly, one round after another. Two buses go round by Benešov, škola (13:35 '
 'and 14:15 out, 14:11 back); the 14:15 is off the pattern (its bus comes back at 14:52 on the main road). '
 'The 18:15 is the bus that ends at Benešov (back from Kořenec at 18:52 only to Benešov): off the pattern.',
 *buses('262', [7, 121, 11, 13, 87, 90, 12, 122, 16, 88], 'Boskovice – Vratíkov – Okrouhlá – Benešov – Kořenec, 30 to 36 minutes, by Benešov, '
       'škola where its own trip goes.'))

CUR = '961'; PRO, PJ = 'Protivanov', 'Prostějov, autobusové stanoviště'
line(CUR, [BOAS, 'Žďárná', 'Benešov', PRO, PJ],
 'Boskovice – Velenov – Žďárná – Benešov – Protivanov; once a day on to Plumlov and Prostějov (15:10, back 17:35). Two buses, each a Simutrans '
 'line on its own trips (next departures of the 28 Sep 2026 feed); one runs the Buková round 14:15 / 15:11. Off the pattern: Boskovice 18:12 '
 'to Protivanov and the Velenov shorts; their stops are on the line. Licence 780961 (Prostějovsko, a paused sheet) also runs into okres Blansko: '
 'Boskovice 14:40 and 17:10, from Prostějov 15:15 (Boskovice 16:48).',
 *buses('961', [15, 20, 19, 22], 'Bus station – Žďárná – Benešov – Protivanov (or Buková), 33 to 51 minutes by several roads.'),
 chain('961 Prostějov', 'One bus: Protivanov 14:03 to Boskovice (14:54), 15:10 by Protivanov and Plumlov to Prostějov (16:48; the feed\'s '
       'next departure), back 17:35 to Boskovice (18:54); then empty to Protivanov.',
       [('961', 18), ('961', 17), ('961', 24)], back_rt=45))

# ------------------------------------------------------------------------------------------------ Letovice
CUR = '271'; KOC, TY, VOZ = 'Letovice, Kochov', 'Letovice, Tyršova parkoviště', 'Velké Opatovice, závod'
line(CUR, [KOC, LET, 'Malá Roudka', VO],
 'Letovice – Chlum – Malá Roudka – Velké Opatovice, run in the afternoon by two buses on two roads, each its own Simutrans line on its real '
 'trips: one goes round Bezděčí every time (and Babolky once), between Velké Opatovice and Kochov, Tyršova parkoviště or the railway station; '
 'the other runs the straight road Velké Opatovice – Kochov. The 12:47 from u školy, the Malá Roudka shorts and the evening bus (Letovice '
 '18:09 round Chlum, Kochov 18:55, back 19:23) are off the pattern.',
 sim('271', 480, 'One bus: Velké Opatovice 13:06 by Bezděčí to Kochov (13:54), Kochov 14:08 by Babolky and Bezděčí to Velké Opatovice (15:00), '
     'back 15:09 by Bezděčí to Tyršova parkoviště (15:48), from there 16:10 to Velké Opatovice (16:51), back 17:06 to the Letovice railway '
     'station (17:40); then empty to Velké Opatovice (34 minutes, as that trip).',
     run('271', 20), run('271', 21), run('271', 26), run('271', 27), run('271', 30), e(LET, VO, 34, 'empty, no stops on the way')),
 sim('271 B', 480, 'One bus on the straight road: Velké Opatovice, závod 14:18 to Kochov (14:58), Kochov 14:59 to Velké Opatovice (15:39), back '
     '16:06 to Kochov (16:52), Kochov 16:55 to Velké Opatovice (17:36); then empty to the factory stop.',
     run('271', 24), run('271', 25, lay=0), run('271', 28), run('271', 29), e(VO, S(VOZ), 3, 'empty, no stops on the way')))

CUR = '272'
line(CUR, [LETZ, LET, 'Deštná', 'Roubanina', VO],
 'Letovice – Deštná – Roubanina – Velké Opatovice, two buses about hourly at :39 from both ends. Each bus is its own Simutrans line on its real '
 'trips; one of them goes by Roubanská (14:38, 16:38). Short trips Velké Opatovice – Slatina are off the pattern.',
 sim('272', 480, 'One bus: Velké Opatovice 13:39 to Letovice, Tyršova parkoviště (14:18), back 14:38 by Roubanská (15:22), 15:39 to Letovice, '
     'u školy (16:21), back 16:38 by Roubanská (17:29), 17:36 to u školy (18:14), back 18:39 (19:17). The round closes at Velké Opatovice.',
     run('272', 14), run('272', 13), run('272', 18), run('272', 17), run('272', 22), run('272', 23)),
 sim('272 B', 480, 'One bus: Letovice, u školy 13:46 to Velké Opatovice (14:25), back 14:39 (15:21), 15:39 (16:27), back 16:42 (17:21), 17:39 '
     '(18:17); then empty to Letovice, u školy (38 minutes, as that trip).',
     run('272', 11), run('272', 16), run('272', 15), run('272', 20), run('272', 19), e(VO, LETZ, 38, 'empty, no stops on the way')))

CUR = '273'; BZ, LN, BRC = 'Březová nad Svitavou, náměstí', 'Letovice, náměstí', 'Brněnec, Moravská Chrastová, pošta'
line(CUR, [LN, BRC, BZ],
 'Letovice – Stvolová – Brněnec – Březová nad Svitavou, hourly: Letovice 13:09, 14:03 (from u školy), 15:09, 16:09, 17:09; Březová 14:20, '
 '15:26, 16:20, 17:26, 18:20. One Simutrans line on these real minutes, read at Letovice, náměstí, on the road past the Brněnec station '
 '(Letostroj II and Slatinka in Letovice). Approximate road: Letovice 13:09 skips Letostroj II and Slatinka; 14:03 starts at u školy and '
 'Tylex jídelna and skips the Brněnec and Březová stations; Březová 15:26 and 17:26 skip the Brněnec and Březová stations; 18:20 skips '
 'Slatinka and Letostroj II. Off the pattern: 12:50 from Březová, 18:09 only to Brněnec.',
 sim('273', 480, 'Letovice, náměstí – Stvolová – Brněnec – Březová nad Svitavou, 27 minutes, back 28, the real 13:09, 14:05 (14:03 from u '
     'školy), 15:09, 16:09, 17:09 and back 14:20, 15:26, 16:20, 17:26, 18:20.',
     rl(LN, BZ, [11, 9, 57, 59, 13], rt=27), rl(BZ, LN, [8, 62, 10, 64, 12], rt=28)))

CUR = '274'; BH = 'Bohuňov, náves'
line(CUR, [LET, 'Křetín', BH],
 'Letovice – Křetín – Lazinov – Bohuňov: Letovice 14:36, 15:06, 16:06, 17:06, 18:36, Bohuňov 12:43, 15:30, 16:30, 17:30, 19:10, typed on '
 'these real minutes. Short trips to Horní Poříčí (13:00, 14:00, back 13:39, 14:33) are off the pattern; their stops are on the line.',
 sim('274', 480, 'Letovice, railway station – Křetín – Lazinov – Bohuňov, 29 minutes, on the real minutes.',
     rl(LET, BH, [25, 17, 23, 27, 29]), rl(BH, LET, [28, 14, 26, 30, 32])))

CUR = '275'; SU = 'Sulíkov'
line(CUR, [LET, SU, OLE],
 'Letovice – Vranová – Sulíkov – Olešnice: Letovice 13:09, 14:06, 15:09, 16:09 (to Sulíkov), 17:09, Olešnice 13:08, 14:08, 15:22, 17:08 and '
 'Sulíkov 16:29, two buses, each a Simutrans line on its own trips. One is the 28 Sep 2026 feed\'s bus all afternoon (Olešnice 13:08, Letovice '
 '14:06, Olešnice 15:22, the Sulíkov round 16:09 / 16:29, Letovice 17:09); the other\'s trips (Letovice 13:09, Olešnice 14:08, Letovice '
 '15:09, Olešnice 17:08) are joined as one bus by assumption (no feed link between them). The 18:09 is the bus going home to Sulíkov. One 275 bus '
 'also runs 255 on 6 of 14 workdays (bus 2BN8433 on 255 course 1 and 275 course 1, ' + REG + '); the lines stay apart.',
 *buses('275', [16, 13, 20, 19, 22, 21, 11, 86, 17, 24], 'Letovice – Vranová – Sulíkov – Olešnice, 31 to 40 minutes.'))

CUR = '276'; HL = 'Kunštát, Hluboké u Kunštátu'
line(CUR, [LET, 'Nýrov', KUN, HL],
 'Letovice – Nýrov – Kunštát, straight (Letovice 15:06, 17:06, 18:06, Kunštát 16:23), or on round Sychotín and Touboř to Hluboké u Kunštátu '
 '(Letovice 14:04 from u školy and 16:06, back 15:00 and 17:00). The 17:06 and 18:06 are the buses going home to Kunštát; the 13:49 '
 'Kunštát – Hluboké – Letovice (14:00) is off the pattern.',
 sim('276', 480, 'Letovice, railway station – Nýrov – Kunštát, náměstí, 22 minutes, the real 15:06, back 16:23. 1 bus.', rl(LET, KUN, [41], notvia=[HL]), rl(KUN, LET, [44], notvia=[HL])),
 sim('276 Hluboké', 480, 'Letovice – Nýrov – Kunštát – Sychotín – Touboř – Hluboké u Kunštátu, 49 minutes, the real 14:04 (from u školy) and '
     '16:06, back 15:00 and 17:00. 2 buses.', rl(LET, HL, [9, 15]), rl(HL, LET, [12, 14])))

CUR = '277'; KH = 'Kořenec, horní zastávka'
line(CUR, [LET, 'Vanovice', SEB, KH, HS],
 'Letovice – Vísky – Vanovice – Šebetov, and on round the castle to Kořenec or Horní Štěpánov: Letovice 13:06, 14:06, 15:06, 17:06, back '
 '12:58 from Horní Štěpánov, 13:40 from Šebetov, 15:24 from Kořenec. Two Šebetov buses come from Boskovice as 251 (card 251). The 15:06 to '
 'Šebetov is off the pattern.',
 sim('277 Kořenec', 480, 'Letovice – Vanovice – Šebetov – Kořenec, horní zastávka, 44 minutes, the real 14:06, back 15:24. 1 bus.', rl(LET, KH, [19]), rl(KH, LET, [20])),
 sim('277 Horní Štěpánov', 480, 'Letovice – Šebetov – Horní Štěpánov, točna, 48 minutes, the real 17:06, back 12:58. 1 bus.', rl(LET, HS, [25]), rl(HS, LET, [14])),
 sim('277 Šebetov', 480, 'Letovice – Vanovice – Šebetov, 29 minutes, the real 13:06, back 13:40 to Letovice, u školy. 1 bus.', rl(LET, SEB, [91]), rl(SEB, LETZ, [92])))

# ------------------------------------------------------------------------------------------------ Jevíčko
CUR = '290'; CE = 'Cetkovice'
line(CUR, [CE, 'Úsobrno, závod', JEV],
 'Cetkovice – Uhřice – Úsobrno – Jaroměřice – Jevíčko: Jevíčko 14:15 – 18:15 hourly, Cetkovice 15:14 – 19:14 hourly, one Simutrans line on '
 'these real minutes. Off the pattern: Cetkovice 13:14 (skips Jaroměřice; its stops are on the line) and the Cetkovice – Úsobrno shorts.',
 sim('290', 480, 'Cetkovice – Uhřice – Úsobrno – Jaroměřice – Jevíčko, 28 minutes, back 29, the real 15:14, 16:14, 17:14, 18:14, 19:14 and '
     'back 14:15, 15:15, 16:15, 17:15, 18:15.', rl(CE, JEV, [15, 17, 19, 21, 23]), rl(JEV, CE, [14, 18, 20, 22, 24])))

CUR = '291'
line(CUR, [JEV, 'Jaroměřice, náves', HS],
 'Jevíčko – Jaroměřice – Úsobrno – Horní Štěpánov: both afternoon rounds are run by through buses of 251 (card 251): the 12:15 / 12:57 bus '
 'goes on from Jevíčko at 13:27 as 251 to Boskovice, and the 14:35 / 15:02 one comes from Boskovice as 251 at 13:47 and goes back at 15:31 as '
 '251 to Boskovice.')

CUR = '245'; KUNI = 'Kunice'
line(CUR, [LYS, KUNI], 'Lysice – Lhota u Lysic – Kunice: Lysice 13:12, 15:12, 16:12, 18:17, Kunice 13:26, 15:26, 18:31, one Simutrans line '
     'on these real minutes. Approximate road: the 18:17 calls at Lysice, škola, not škola točna. The 16:12 is off the pattern.',
 sim('245', 480, 'Lysice, pohostinství – Záoboří – Lhota u Lysic – Kunice, 14 minutes, back 12, the real 13:12, 15:12, 18:17 and back 13:26, '
     '15:26, 18:31.', rl(LYS, KUNI, [10, 12, 52]), rl(KUNI, LYS, [11, 13, 51])))

CUR = '313'; LYT, KUZ = 'Lysice, škola točna', 'Kuřim, železniční stanice'
line(CUR, [LYT, LYS, 'Býkovice', 'Lipůvka', KUZ],
 'Lysice – Býkovice – Brťov-Jeneč – Lipůvka – Kuřim: Lysice 12:33, 13:33, 14:33, 15:33 (from škola točna), 16:36, 18:36 (from pohostinství), '
 'Kuřim 13:30, 14:30, 15:30, 16:30, 18:30, 19:30, typed on these real minutes, read at Lysice, pohostinství. 235 + 313 is on card 235.',
 sim('313', 480, 'Lysice, škola točna – Býkovice – Lipůvka – Kuřim, railway station, 56 minutes, on the real minutes.',
     rl(LYT, KUZ, [17, 13, 15, 19, 21, 23], knot=LYS), rl(KUZ, LYS, [18, 14, 16, 20, 22, 24])))

CUR = '157'; VYS, HAB, BUK, AZ, KRT, RAC = 'Vyškov, autobusové nádraží', 'Habrůvka', 'Bukovinka', 'Adamov, železniční stanice', 'Křtiny, náměstí', 'Račice-Pístovice, Račice, točna'
line(CUR, [VYS, RAC, BUK, KRT, HAB, AZ],
 'Vyškov – Račice – Bukovinka – Křtiny – Habrůvka – Adamov, run by four buses, each a Simutrans line on its own trips (next departures '
 'of the 28 Sep 2026 feed, the same trips on 15 Dec; every link from the feed): two Vyškov buses alternate Habrůvka and '
 'Račice, točna rounds, one Adamov bus runs Bukovinka, Habrůvka and Křtiny, one Křtiny – Bukovinka – Adamov. Off the pattern: Křtiny 13:15 '
 'to Vyškov, Vyškov 18:43 to Křtiny and Adamov 18:55 to Račice (their stops are on the lines), and the Adamov bus\'s first trip, Adamov 11:25 to '
 'Bukovinka: typed, it would come back at 19:25 with no real bus, so that bus starts at Bukovinka 13:06 and goes back there without passengers.',
 *buses('157', [131, 114, 117, 120, 121, 124, 125, 140, 13, 22, 19, 26, 21, 42, 30, 113, 116, 115, 118, 119, 122, 123, 40, 17, 24, 31],
        'Vyškov – Račice – Bukovinka – Křtiny – Habrůvka – Adamov, as its own trips go.',
        names=['157', '157 Adamov', '157 B', '157 Křtiny']))

CUR = '201'; ZID, JED = 'Brno, Židenice, nádraží', 'Jedovnice, garáže ČAD'
line(CUR, [ZID, 'Ochoz u Brna, obecní úřad', KRT, JED],
 'Brno, Židenice – Ochoz – Křtiny – Jedovnice every 30 minutes until 16:39 (Brno :09 / :39, Jedovnice :01 / :31), then hourly at :09 / :01; '
 'the 17:39 from Brno is a bus going home to the Jedovnice garage. Brno – Křtiny every 30 minutes 14:25 – 16:54 (back from Křtiny 15:06 – '
 '16:06 and 17:45). The 13:56 to Ochoz through Horníkova and the 18:39 to Habrůvka are off the pattern.',
 sim('201', 60, 'Brno, Židenice, nádraží – Ochoz u Brna – Křtiny – Jedovnice, garáže ČAD, 48 to 51 minutes, every hour at :09 and :01.',
     leg(ZID, JED, 9, sp=45), leg(JED, ZID, 1, sp=60)),
 sim('201 :39', 480, 'The same road, the real 13:39, 14:39, 15:39, 16:39 and back 13:31, 14:31, 15:31, 16:31.',
     rl(ZID, JED, sp_at(ZID, ['13:39', '14:39', '15:39', '16:39'])), rl(JED, ZID, sp_at(JED, ['13:31', '14:31', '15:31', '16:31']))),
 sim('201 Křtiny', 480, 'Brno, Židenice, nádraží – Ochoz u Brna – Křtiny, 40 minutes, on the real minutes: 14:25, 14:54, 15:25, 15:54, back '
     '15:06, 15:36, 16:06, 17:45. The 16:25 and 16:54 stay at Křtiny (no trip back that hour).',
     rl(ZID, KRT, [39, 43, 47, 51], notvia=[JED]), rl(KRT, ZID, [50, 54, 58, 66], notvia=[JED], lay=1)))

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
c['unmodelled'] = {}
c['coverage_exceptions'] = {
 'Brno, Horníkova': 'A Brno city stop on the 13:56 of 201 to Ochoz; Brno town buses serve it (Brno: buses).'}
c['owner_checks'] = [
 ['Coverage', 'Brno, Horníkova is left off the lines: a Brno city stop on the 13:56 of 201 to Ochoz, served by Brno town buses.',
  'Horníkova on 201 (the 13:56 to Ochoz and the 14:23 back, every 480) +1 bus.']]
c['network_state'] = [['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable; no diversion version is valid on 15 Dec.']]
c['other_sheets'] = {'velkomeziricsko': dict(label='Velkomeziříčsko · Bystřicko', short='Velkomeziříčsko · Bystřicko sheet',
                                              schedule='../velkomeziricsko/data/derived/schedule.json')}
# Card texts after the 2-minute turns (19 Dec 2026): the bus counts and the same-minute turns the cards named
TXT2 = {
 ('201', '201'): [('', ' At Jedovnice the bus waits at least 2 minutes (the timetable turns it in 1 minute).')],
 ('201', '201 :39'): [('', ' At Jedovnice the bus waits at least 2 minutes (the timetable turns it in 1 minute).')],
 ('223', '223'): [('The bus turns at Těchov and Klepačov in the same minute.', 'The bus runs round the turning loop at Klepačov in the same minute; at Těchov it waits at least 2 minutes (the timetable turns it there in the same minute), so the circuit takes four buses.')],
 ('223', None): [('One Simutrans line, each bus a Těchov round and later an Obůrka round.', 'One Simutrans line, each bus a Těchov round and later an Obůrka round; four buses, as a bus waits at least 2 minutes at Těchov.')],
 ('254', '254 + 255'): [('back at once to the Letovice railway station', 'back to the Letovice railway station'), ('', ' At Třebětín the bus waits at least 2 minutes (the timetable turns it there at once), so the line takes two buses.')],
 ('255', '255'): [('', ' At the Letovice railway station the 16:33 leaves in the minute the 16:06 arrives; with 2 minutes there the line takes two buses.')],
}
for (L_, sn_), reps_ in TXT2.items():
    o_ = LINES[L_] if sn_ is None else next(x for x in LINES[L_]['sim'] if x['name'] == sn_)
    k_ = 'note' if sn_ is None else 'why'
    for a_, b_ in reps_:
        if not a_: o_[k_] += b_; continue
        assert a_ in o_[k_], (L_, sn_, a_); o_[k_] = o_[k_].replace(a_, b_, 1)
# 313 at Kuřim (coordinator round 3, 19 Dec 2026): what the game does at the station
LINES['313']['sim'][0]['why'] += (' At Kuřim the bus leaves a minute after it arrives (13:29 → 13:30, 14:29 → 14:30, 15:29 → 15:30, 16:29 → 16:30, 19:29 → 19:30), as the real bus does '
    '(IDS JMK feed next departures, the same minutes on 15 Dec); only the bus from Lysice 16:36 waits there an hour, from 17:29 to the 18:30.')
# Turns (coordinator ruling, 19 Dec 2026): a turn is at least 2 minutes unless the terminus is a loop the bus runs through or the IDS JMK
# feed (28 Sep, the same trips on 15 Dec) shows the real bus making it. These departures turned in 0-1 minutes with no such evidence
# (scratch fixer2/turns.md): they wait at least 2 minutes and the line's bus count follows (05_schedule).
TURN2 = [
 ('201', '201', 1, 'Jedovnice, garáže ČAD'),
 ('201', '201 :39', 1, 'Jedovnice, garáže ČAD'),
 ('223', '223', 1, 'Blansko, Těchov'),
 ('254', '254 + 255', 1, 'Letovice, Třebětín'),
 ('255', '255', 3, 'Letovice, železniční stanice')]
for L_, sn_, i_, fr_ in TURN2:
    g_ = next(x for x in LINES[L_]['sim'] if x['name'] == sn_)['legs'][i_]
    assert g_['fr'] == fr_ and not g_.get('untimed'), (L_, sn_, i_, g_['fr'])
    g_['lay'] = 2
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(ASSUMED, open(os.path.join(ROOT, 'data', 'derived', 'assumed_links.json'), 'w'), indent=0)
print('assumed links (no feed evidence):', ' '.join(f'{a}->{b}' for a, b in ASSUMED))
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'through trips:', len(RUNS))

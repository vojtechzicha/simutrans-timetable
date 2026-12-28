"""Pelhřimov, autobusové nádraží: a stand for every departure, on the station as it stands in the owner's game (save of 22 Dec 2026: 2 x 6 tiles, the real stand numbers, six waiting bays, set-down V north of it).
Reads data/derived/schedule.json, run by scripts/run.py after 05_schedule. Writes config.json -> bus_station and data/derived/station.json: per stand and waiting bay every bus of the day with the minutes it stands
there, the clashes (two buses in one place at once) and the most buses waiting at once.
Rules: the real stand of the line (324: 13, really 6 and 7); 401 on 15, 350410 on 16, 1 and 3 on 17, 2 and 4 on 18 as the owner has them; lines 3, 4 and 350410 wait at Pelhřimov, ICOM and only call at their stand.
A line alone on its stand waits there; a line that would meet another bus there waits in a waiting bay of lane B (302 at Pelhřimov, ICOM) and drives up some minutes before it leaves.
Tested on 28 Dec 2026 by the session Game (registers/_coordinate/resume/Game-files/pelhrimov-station-test): all 409 departures of the day on time and in their own bay, with one waypoint at the lane's end before the stand (WAY). The game gives a bus any free waiting bay, so the page names none.
SIDE names the lines whose buses come from the other end of the lane than their stand faces: they drive round the station."""
import collections, json, os, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
c = json.load(open(P, encoding='utf-8')); S = lib.load('schedule.json'); T = lib.load('trips.json'); PA = 'Pelhřimov, autobusové nádraží'; Q = 1440
LANES = {'lane A southbound': ['18', '17', '16', '15', '14', '13'], 'lane A northbound': ['7', '8', '9', '10', '11', '12'], 'lane B southbound': ['6', '5', '4', '3', '2', '1']}        # north to south; lane B northbound = the six waiting bays
def where(st): return next(f'{l}, tile {v.index(st) + 1} from the north' for l, v in LANES.items() if st in v)
# Simutrans line -> (stand, where it waits first: a waiting bay 1-6, 'ICOM' or None = at the stand, minutes on the stand before it leaves)
SIM = {'250': ('4', 1, 5), '250 Humpolec': ('4', None, 0), '259': ('4', None, 0), '258': ('2', None, 0), '302': ('2', 'ICOM', 2), '280': ('9', 3, 10), '280 Nová Cerekev': ('9', 4, 10),
       '281 + 287': ('10', None, 0), '281 Libkova Voda': ('10', 5, 10), '290': ('8', None, 0), '300 rychlík': ('1', None, 0), '301': ('6', None, 0), '301 Rovná': ('6', None, 0), '320': ('3', None, 0), '321': ('3', None, 0),
       '324': ('13', None, 0), '325': ('7', 6, 10), '325 Vokov': ('7', None, 0), '326': ('11', None, 0), '925 + 929': ('12', 2, 13), '925': ('12', 2, 13), '905': ('14', None, 0),
       '350410': ('16', 'ICOM', 1), '350430': ('16', None, 0), '1': ('17', None, 0), '2': ('18', None, 0), '3 via nádraží': ('17', 'ICOM', 1), '3 via Pod Floriánem': ('17', 'ICOM', 1), '4': ('18', 'ICOM', 1)}
WAY = {'13 to 18': '3222,3015', '1 to 6': '3223,3015', '7 to 12': '3222,3022', 'waiting': '3223,3022'}      # the waypoint before the stand, coordinates in the owner's save
THROUGH = {('300', 'Pacov, autobusové nádraží'): '5', ('300', 'Jihlava, autobusové nádraží'): '1'}     # a bus that runs straight on: the stand per direction
SIDE = {'321': 'south', '905': 'south', '324': 'south', '280': 'north', '280 Nová Cerekev': 'north', '326': 'north'}
clock = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
def off(g):                                              # minutes from the first stop of a row to PA on the way: the real trips that run that road
    st = g['stops']; o = 0
    for a, b in zip(st, st[1:]):
        d = [t['times'][i + 1] - t['times'][i] for l in g['lines'] for t in T[l] for i in range(len(t['stops']) - 1) if lib.AL(lib.nm(t['stops'][i])) == a and lib.AL(lib.nm(t['stops'][i + 1])) == b]
        o += statistics.median(d) if d else 1
        if b == PA: return round(o)
use = collections.defaultdict(list); rows = []
def put(line, st, a, d, to):
    """one bus: it comes at a, leaves at d (minutes of the day, d >= a)"""
    w, h = SIM[line][1:] if line in SIM and to[:4] != 'sets' else (None, 0); s = max(a, d - h) if w else a
    if s > a: use[f'waiting bay {w}' if w != 'ICOM' else 'Pelhřimov, ICOM'].append((a, s, line, to))
    use[st].append((s, d, line, to)); rows.append(dict(line=line, stand=st, comes=clock(a), waits=str(w) if s > a else '', at_stand=clock(s), leaves=clock(d), to=to))
for L, x in S.items():
    if L[0] == '_': continue
    for y in x['sim']:
        n, E, legs = y['name'], y['every'], y['legs']; arr, dep = [], []
        for i, g in enumerate(legs):
            nx = legs[(i + 1) % len(legs)]
            if not g['untimed'] and PA in g['stops'][1:-1]:
                for r in g['real']:
                    for m in range(r, Q, E):
                        t = m + off(g); a, d = (t - 4, t) if n == '300' else (t - 1, t); put(n, THROUGH.get((n, g['to']), SIM.get(n, ('?',))[0]), a, d, g['to'])
            if g['to'] == PA:
                if nx['untimed']:
                    for a in [r + g['rt'] for r in g['real']]:
                        for m in range(a, a + Q, E): put(n, SIM[n][0], m, m + 1, 'sets down, leaves empty')
                else: arr += [(r + g['rt'], nx) for r in g['real']]
            if g['fr'] == PA and legs[i - 1]['to'] != PA and not g['untimed']: raise SystemExit(f'{n}: starts at the station without coming there')
        for g in legs:                                   # the departures of each row that starts here, with the buses that came in on the row before it, one after the other
            if g['untimed'] or g['fr'] != PA: continue
            A = sorted(a for a, nx in arr if nx is g); D = sorted(g['real']); best = None
            for k in range(len(D) + 1):
                w = [((D[(j + k) % len(D)] - a - 1) % E) + 1 for j, a in enumerate(A)]
                if best is None or sum(w) < sum(best): best = w
            for a, w in zip(A, best):
                for m in range(a, a + Q, E): put(n, SIM[n][0], m, m + w, g['to'])
for m in range(35, Q, 60): put('401 (Benešovsko)', '15', m - 10, m, 'Praha, Roztyly')      # typed on the Benešovsko page: in at :25, out at :35
clash = []
for st, u in sorted(use.items()):
    if st == 'Pelhřimov, ICOM': continue
    iv = [((a + k), (d + k), l) for a, d, l, to in u for k in (-Q, 0, Q)]; iv = sorted({v for v in iv if v[1] > 0 and v[0] < Q})
    for i, p in enumerate(iv):
        for q in iv[i + 1:]:
            if q[0] < p[1]: clash.append((st, clock(q[0] % Q), min(p[1], q[1]) - q[0], *sorted((p[2], q[2]))))
clash = sorted(set(clash)); bays = [v for k, u in use.items() if k.startswith('waiting bay') for v in u]; at = lambda B, m: sorted({l for a, b, l, _ in B if a <= m < b or a <= m + Q < b})
peak = max((sum(a <= m < b or a <= m + Q < b for a, b, _, _ in bays), -m) for m in range(720, 1200)); icom = max(sum(a <= m < b or a <= m + Q < b for a, b, _, _ in use['Pelhřimov, ICOM']) for m in range(Q))
over = sum(sum(a <= m < b or a <= m + Q < b for a, b, _, _ in bays) > 6 for m in range(Q))
print('stands used:', sum(k[0].isdigit() for k in use), '| clashes, stands and waiting bays, whole day:', len(clash)); [print('  ', *x) for x in clash]
print('most buses in the six waiting bays at once:', peak[0], 'first at', clock(-peak[1]), '|', ', '.join(at(bays, -peak[1])), '| minutes of the day with more than 6:', over, '| most at Pelhřimov, ICOM:', icom)
def wait(w, h): return 'at the stand' if w is None else ('in a waiting bay' if w != 'ICOM' else 'at Pelhřimov, ICOM') + f', on the stand {h} minute{"" if h == 1 else "s"} before it leaves'
sim = {k: dict(stand=v[0], bay=where(v[0]), waits=wait(v[1], v[2]), hold=isinstance(v[1], int), **(dict(waiting_bay=v[1], hold_before=v[2]) if v[1] else {}), **({'comes_from': SIDE[k]} if k in SIDE else {})) for k, v in SIM.items()}
sim['300'] = dict(stand='5 / 1', bay='towards Pacov ' + where('5') + '; towards Jihlava ' + where('1'), waits='runs straight through', hold=False, rows={'Pacov, autobusové nádraží': '5', 'Jihlava, autobusové nádraží': '1'})
old = json.load(open(os.path.join(PIPE, 'pelhrimov', 'config.json'), encoding='utf-8'))
c['bus_station'] = dict(stop=PA, tiles='2 lanes of 6 tiles, as built in the game', lanes=LANES, waiting_bays='lane B northbound, 6 tiles, numbered 1 to 6 from the north here (no numbers in the game)', set_down='V, north of the stands', sim=sim,
                        in_use={'15': '401 (Benešovsko page)', '16': '350410', '17': 'town lines 1 and 3', '18': 'town lines 2 and 4'}, waypoints=WAY, round=['321', '905', '324', '280', '280 Nová Cerekev', '326'])
# "Lines by stand": Pelhřimov's table of 30 Nov 2026 is out (Trado-Bus 760999 is gone, 350430 is new; the plan above says each line's stand). Pacov's stays: its workday counts equal the January trips.
c['stand_tables'] = [t for t in old['stand_tables'] if t['id'] == 'stands-pacov']
for t in c['stand_tables']:
    t['rows'] = [[x.replace('n. Sáz. (5 end', 'nad Sázavou (4 end').replace('no stand on IDOS', 'stand not known') for x in r] for r in t['rows']]
    t['note'] = t['note'].replace('Stands 1–5 and 8 are used; IDOS names no stands 6 and 7.', 'Stands 1–5 and 8 are used.')
    t['note'] = t['note'].replace('Of these lines only 300 is on this sheet.', 'Of these lines 270, 300, 304, 305 and 923 are on this page, 406 and 865 on the Benešovsko page.')
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
lib.save('station.json', dict(rows=sorted(rows, key=lambda r: (int(r['stand']), int(r['leaves'].split(':')[0]) * 60 + int(r['leaves'].split(':')[1]))), clashes=[dict(zip(('place', 'from', 'minutes', 'line1', 'line2'), x)) for x in clash], waiting_bays_most=peak[0]))

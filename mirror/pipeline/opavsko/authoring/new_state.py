"""Writes ../config.json (Opavsko · Hlučínsko, regional lines) and ../../opava/config.json (Opava: trolleybuses and town buses), timetable of
Tue 15 Dec 2026 (cr-plan/data/raw/jdf/2026-12-11), rules of 22 Dec 2026. Every line is set by hand in lines_1222.py; each row's stop list and
running time are the road of a real trip (roads(): the trip named by `road`, else the road most of the row's own trips run, 12:00-20:00 first).
python3 -X utf8 authoring/new_state.py [--bare]     --bare: before 02_timetable has read the trips (no roads yet)
The source pipeline ../odis-regional-opavsko (published v11, timetable of 20 Oct 2026) is only read: it still rebuilds as it was."""
import collections, copy, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(HERE); PIPE = os.path.dirname(BASE)
sys.path.insert(0, HERE)
SRC = json.load(open(os.path.join(PIPE, 'odis-regional-opavsko', 'config.json'), encoding='utf-8'))
import lines_1222 as LX, texts_1222 as TX
BARE = '--bare' in sys.argv
JDF = '../cr-plan/data/raw/jdf/2026-12-11/'
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
mn = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])

def common(c):
    c['vehicle_day'] = '2026-12-15'                    # the shared 02 reads the service day from here
    c['vehicle_day_label_en'] = c['service_day_label_en'] = 'Tuesday 15 Dec 2026'
    c['vehicles_from'] = dict(day='2026-10-20', label='Tuesday 20 Oct 2026', why='ODIS live map poll of 20 Oct 2026 and the registers of 22 Oct, as on the source sheet (v11)')
    c['network_state_label'] = '15 Dec 2026'
    c['jdf'] = dict(SRC['jdf'], zip=JDF + 'JDF_bus.zip', extra_zips=[JDF + 'JDF_mestske.zip'],
                    export_label='CIS JŘ bus export of 9 Dec 2026 (downloaded 11 Dec), the version valid on Tue 15 Dec 2026',
                    extra_label='CIS JŘ city-transport export of 11 Dec 2026, for the Opava trolleybus lines 905201–905204')
    c['live'] = dict(SRC['live'], fleet='../odis-regional-opavsko/data/derived/fleet.json', note='No poll on the new timetable is read here.')
    c['snapshot'] = '2026-12-15'                       # data/raw/2026-12-15/live_compact.json: empty
    for k in ('artifact_url', 'post_roster', 'keep_roster', 'keep_roster_why', 'fill_designed', 'output_html', 'draft', 'texts'): c.pop(k, None)
    c['regular_not_diversion'] = {}
    return c

_T = {}
def trips(base):
    if base not in _T:
        sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = os.path.join(PIPE, base)
        import lib
        _T[base] = {L: [dict(lic=t['lic'], sp=t['sp'], tm=t['times'], st=[lib.AL(lib.nm(x)) for x in t['stops']]) for t in tr] for L, tr in lib.load('trips.json').items()} \
            if base == 'opavsko' else {L: [dict(lic=t['lic'], sp=t['sp'], tm=t['times'], st=[lib.AL(lib.nm(x)) for x in t['stops']]) for t in tr]
                                       for L, tr in json.load(open(os.path.join(PIPE, base, 'data', 'derived', 'trips.json'), encoding='utf-8')).items()}
    return _T[base]
def cd(a, b, P): return min((a - b) % P, (b - a) % P)
def roads(base, L, spec):
    """fills stops, rt and the minute of every stop into each leg of the line; returns them for the typed check"""
    T = trips(base); out = {}
    for s in spec['sim']:
        P = s['every']; arr = []; came = None; o = out.setdefault(s['name'], [])
        for g in s['legs']:
            slots = [mn(x) for x in g.get('at', [])] or arr
            if 'stops' in g and 'rt' in g:
                n = len(g['stops']); o.append(dict(offs=[round(g['rt'] * k / (n - 1)) for k in range(n)], trip=None)); arr = [x + g['rt'] for x in slots]; g.pop('road', None); continue
            C = []
            for l in g.get('lines', [L]):
                for t in T[l]:
                    st = t['st']
                    if g['fr'] not in st: continue
                    i = st.index(g['fr']); tgt = g['core_to'] if g.get('ext') else g['to']
                    if tgt not in st[i + 1:]: continue
                    j = len(st) - 1 - st[::-1].index(tgt)                       # the last time it comes there (234 passes the Březová school twice)
                    if any(v not in st for v in g.get('via', [])) or any(v in st for v in g.get('notvia', [])): continue
                    C.append((t['tm'][i], [x - t['tm'][i] for x in t['tm'][i:j + 1]], tuple(st[i:j + 1]), f"{t['lic']}/{t['sp']}"))
            assert C, (L, s['name'], g['fr'], g['to'], 'no trip runs this leg')
            lo = -1 if g.get('untimed') else -3; hi = 16 if g.get('untimed') else 3
            near = lambda d: any(lo <= ((d - x + 60) % P) - 60 <= hi for x in slots) if P > 120 else any(cd(d, x, P) <= 3 for x in slots)
            if g.get('road'):
                c = [x for x in C if hm(x[0]) == g['road']]; assert c, (L, s['name'], g['fr'], g['to'], 'no trip at', g['road'], sorted(hm(x[0]) for x in C))
                best = c[0]
            else:
                w = collections.Counter()
                for x in C: w[x[2]] += (10 if 720 <= x[0] < 1200 else 1) if near(x[0]) else 0.001
                p = max(w, key=lambda q: (w[q], len(q)))
                own = [x for x in C if x[2] == p and near(x[0])] or [x for x in C if x[2] == p]
                own.sort(key=lambda x: (not 720 <= x[0] < 1200, x[1][-1])); aft = [x for x in own if 720 <= x[0] < 1200] or own; best = aft[len(aft) // 2]
            stops, offs = list(best[2]), list(best[1])
            if g.get('pre'):                               # stops before the timed one (290 starts at Muglinovská, three minutes before sad B. Němcové)
                t = next(t for l in g.get('lines', [L]) for t in T[l] if f"{t['lic']}/{t['sp']}" == best[3]); i = t['st'].index(g['fr']); a = t['st'].index(g['pre'])
                stops = t['st'][a:i] + stops; offs = [x - t['tm'][i] for x in t['tm'][a:i]] + offs
            for z, m in g.get('ext', []): stops.append(z); offs.append(offs[-1] + m)
            for after, z, m, more in g.get('add', []):                     # a stop most of the row's real trips have and the named trip hasn't: (after this stop, stop, minutes on, minutes the row gets longer)
                i = stops.index(after); stops.insert(i + 1, z); offs = offs[:i + 1] + [offs[i] + m] + [x + more for x in offs[i + 1:]]
            wait = 0
            if g.get('untimed') and came is not None: wait = best[0] - came; wait = wait if 0 <= wait <= 16 else 0      # the real stand where the number changes
            if 'rt' in g: offs = [round(x * g['rt'] / offs[-1]) for x in offs]
            g['stops'] = stops; g['rt'] = offs[-1] + wait; o.append(dict(offs=[x + wait for x in offs], trip=best[3], d=hm(best[0]), wait=wait, **({'plus': [z for _, z, _, _ in g['add']]} if g.get('add') else {})))
            arr = [x + g['rt'] for x in slots]; came = best[0] + best[1][-1]
            for k in ('road', 'ext', 'pre'): g.pop(k, None)
        for g in s['legs']:
            for k in ('road', 'ext', 'pre', 'add'): g.pop(k, None)
    return out

def lines_for(base, specs):
    out = {}; R = {}
    for L in specs:
        sp = copy.deepcopy(specs[L])
        if BARE: sp['sim'] = []
        else: R[L] = roads(base, L, sp)
        out[L] = sp
    return out, R

# Opavsko · Hlučínsko: the regional lines (902, 903, 904) and the other licences of the same lines (coordinator, 22 Dec 2026: 261, 678 and 920 with all of theirs)
reg = common(copy.deepcopy(SRC)); reg['title'] = 'Opavsko · Hlučínsko'
reg['areas'] = [a for a in SRC['areas'] if a['prefix'] in ('902', '903', '904')]
reg['jdf']['extra_lics'] = {'853260': 'opavsko', '884263': 'opavsko', '884270': 'opavsko', '884285': 'hlucinsko', '882261': 'opavsko', '884678': 'vitkovsko', '854920': 'opavsko'}
city = common(copy.deepcopy(SRC)); city['title'] = 'Opava'; city['areas'] = [a for a in SRC['areas'] if a['prefix'].startswith('905')]
reg['lines'], RR = lines_for('opavsko', LX.LINES); city['lines'], RC = lines_for('opava', LX.CITY)
reg['unmodelled'], city['unmodelled'] = TX.UNMODELLED, TX.UNMODELLED_CITY
reg['owner_checks'], city['owner_checks'] = TX.CHECKS, TX.CHECKS_CITY
# stops outside this area that only another page's line serves: 555 moves to Karvinsko, 691-693 (the trips not joined here) and 615/620 are Novojičínsko's
reg['other_sheets'] = {'karvinsko': dict(lines=['555'], label='Karvinsko · Orlovsko · Havířovsko', short='Karvinsko page', why='555'),
                       'novojicinsko': dict(lines=['615', '620', '691', '692', '693'], label='Novojičínsko', short='Novojičínsko page', schedule='../novojicinsko/data/derived/schedule.json', why='615, 620 and 691–693'),
                       'bruntalsko': dict(lines=[], label='Bruntálsko', short='Bruntálsko page', schedule='../bruntalsko/data/derived/schedule.json'),
                       'opava': dict(lines=[], label='Opava', short='Opava page', schedule='../opava/data/derived/schedule.json')}
city['other_sheets'] = {'opavsko': dict(lines=[], label='Opavsko · Hlučínsko', short='Opavsko · Hlučínsko page', schedule='../opavsko/data/derived/schedule.json')}
reg['coverage_exceptions'] = TX.COVERAGE; city['coverage_exceptions'] = TX.COVERAGE_CITY
reg['area_home'] = SRC.get('area_home', {}); city['area_home'] = {}
reg['network_state'] = city['network_state'] = []
OP = os.path.join(PIPE, 'opava'); os.makedirs(OP, exist_ok=True)
json.dump(reg, open(os.path.join(BASE, 'config.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(city, open(os.path.join(OP, 'config.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if not BARE: json.dump(dict(opavsko=RR, opava=RC), open(os.path.join(HERE, 'roads.json'), 'w', encoding='utf-8'), ensure_ascii=False)
for b in (BASE, OP):
    d = os.path.join(b, 'data', 'raw', '2026-12-15'); os.makedirs(d, exist_ok=True); f = os.path.join(d, 'live_compact.json')
    if not os.path.exists(f): json.dump(dict(plates={}, note='no poll on the 15 Dec timetable'), open(f, 'w'))
print('opavsko', len(reg['lines']), 'lines,', sum(len(x['sim']) for x in reg['lines'].values()), 'Simutrans lines; opava', len(city['lines']), 'lines,', sum(len(x['sim']) for x in city['lines'].values()))

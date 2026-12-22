"""JDF export -> derived/trips.json, versions.json, line_class.json: the shared odis-regional-hko/scripts/02_timetable.py, run on this
sheet with two additions (the Svitavsko reader, extended; copied from Pardubicko for Olomoucko, where neither changes a trip on 15 Dec):
- a stop listed twice in a row on one trip (a terminal's arrival and departure rows, or a detour the trip does not make, which leaves
  both tariff rows of its turning stop at the same minute) is kept once; the count is printed as 'double rows';
- a trip that crosses the border (a stop named CLO or ZOLL: the coach 000273 Charkov - Pardubice, two days on the road) is put in its
  tariff order (kilometres up), its clock times made to run on past each midnight, and cut to its part in Czechia: the stops whose
  country (Zastavky) is CZ, customs points left out (CLO is not a stop: rules/bus-sheets.md "Coaches"). Its times then start on the day it
  enters or leaves Czechia.
Where two versions of a licence are valid on the same dates, config.jdf.prefer_inner names the one to read (650614).
Every other trip's running order is checked against the tariff order (the shared reader sorts a trip's stops by time alone): on this
export none is out of order.
Olomoucko adds two: a trip that runs on the service day but on fewer than four of the workdays 14-18 Dec is left out (day_specific.json), and of a
licence shared with another page only the trips of this one are kept (scope.json only_through: coach 721308, its Olomouc - Zlín trips). A licence
with a read_day in scope.json is read on that day (coach 000015 runs daily only from 1 Jan 2027 and has no trip on 15 Dec).
Then the scope check: every licence of scope.json, its version valid on the service day, its trip count.
Run:  python3 -I -X utf8 scripts/02_timetable.py      (-I: the export is untrusted data)"""
import os, sys, runpy, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
sys.path.insert(0, HKO); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib

FIXED = collections.Counter(); DAYSPEC = []
import json as _js
ONLY = {l: x['only_through'] for x in _js.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))['lines'] if x.get('only_through') for l in x['lic']}
KM = lambda r: 9 if len(r) >= 15 else 8 if len(r) >= 12 else 7       # the column of the kilometres in Zasspoje, by file version
CZ = {l: x['czech_towns'] for x in _js.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))['lines'] if x.get('czech_towns') for l in x['lic']}   # 000277 leaves the country of its stops blank
READ = {l: datetime.date.fromisoformat(x['read_day']) for x in _js.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))['lines'] if x.get('read_day') for l in x['lic']}
def jdf_trips(tables, d):
    d = READ.get(tables['Linky'][0][0], d)
    trips = lib.tramlib.jdf_trips(tables, d)             # which trips run on the day: the shared rule
    # a licence shared with another page (scope.json only_through): only the trips that call in that town are ours (721308: Zlín)
    only = ONLY.get(tables['Linky'][0][0])
    if only:
        n0 = len(trips); trips = [t for t in trips if any(x.split(',')[0] == only for x in t['stops'])]; FIXED[f'trips of {tables["Linky"][0][0]} left to its other page'] += n0 - len(trips)
    # a trip that runs on the service day but on fewer than four of the five workdays 14-18 Dec 2026 (a Tuesday-and-Thursday code)
    # is not an every-workday trip: left out and listed in derived/day_specific.json (891348's 15:15 and 15:23)
    wk = collections.Counter()
    for k in range(-1, 4):
        for t in lib.tramlib.jdf_trips(tables, d + datetime.timedelta(days=k)): wk[t['sp']] += 1
    for t in [t for t in trips if wk[t['sp']] < 4]:
        DAYSPEC.append(dict(lic=tables['Linky'][0][0], sp=t['sp'], dep=t['dep'], fr=t['fr'], to=t['to'], days=wk[t['sp']])); trips.remove(t); FIXED['day-specific trips left out'] += 1
    zast = {r[0]: ','.join(x for x in r[1:4] if x) for r in tables['Zastavky']}
    cty = {zast[r[0]]: r[5] for r in tables['Zastavky'] if len(r) > 5}
    mins = lib.tramlib._mins; raw = collections.defaultdict(list)
    for r in tables['Zasspoje']:
        ia, idp = (10, 11) if len(r) >= 15 else (9, 10) if len(r) >= 12 else (8, 9)
        a, dp = mins(r[ia]), mins(r[idp]); t = dp if dp is not None else a
        if t is None: continue
        raw[r[1]].append((int(r[2]), zast[r[3]], a if a is not None else t, t, int(r[KM(r)]) if (r[KM(r)] or '').isdigit() else None))
    for tr in trips:
        st = [x[:4] for x in raw[str(tr['sp'])]]
        if any(x[1].endswith((',CLO', ',ZOLL')) for x in st):
            # a cross-border trip: tariff order by kilometres, times run on past midnight, cut to the Czech side of the border
            km = sorted(raw[str(tr['sp'])], key=lambda x: (x[4], x[0])); out, add, last = [], 0, -1
            for n, s_, a, t, _ in km:
                if a + add < last: add += 1440
                out.append((n, s_, a + add, t + add + (1440 if t < a else 0))); last = out[-1][3]
            # the part in Czechia: the stops whose country (Zastavky field 6) is CZ, customs points left out
            ctown = CZ.get(tables['Linky'][0][0], [])
            out = [x for x in out if (cty.get(x[1]) == 'CZ' or x[1].split(',')[0] in ctown) and not x[1].endswith((',CLO', ',ZOLL'))]
            out[-1] = (*out[-1][:3], out[-1][2])               # cut at the border, the trip ends with its arrival, not with its departure for abroad
            sh = (out[0][3] // 1440) * 1440; out = [(n, s_, a - sh, t - sh) for n, s_, a, t in out]
            new = [x[1] for x in out]; FIXED['cross-border trips cut to Czechia'] += 1
            tr.update(stops=new, times=[x[3] for x in out], fr=new[0], to=new[-1], dep=out[0][3], arr=out[-1][2]); continue
        ts = [x[3] for x in st]
        if max(ts) >= 1320 and min(ts) < 240: st = [(n, s, a + (1440 if a < 240 else 0), t + (1440 if t < 240 else 0)) for n, s, a, t in st]; FIXED['past midnight'] += 1
        st = sorted(st)                                  # tariff order
        up = sum((y[3] > x[3]) - (y[3] < x[3]) for x, y in zip(st, st[1:]))
        assert up != 0, (tr['sp'], st)
        st.sort(key=lambda x: (x[3], x[0] if up > 0 else -x[0]))
        # the order must be the tariff order or its exact reverse, or the trip's times contradict the stop list
        nums = [x[0] for x in st]
        if nums != sorted(nums, reverse=up < 0): FIXED['not in tariff order'] += 1; print('  trip', tr['sp'], 'is not in tariff order', nums)
        new = [x[1] for x in st]
        if new != tr['stops']: FIXED['trips re-ordered'] += 1
        tr.update(stops=new, times=[x[3] for x in st], fr=new[0], to=new[-1], dep=st[0][3], arr=st[-1][2])
        # a stop twice in a row (a terminal's arrival and departure rows): keep one
        k = [i for i in range(len(new)) if i == 0 or new[i] != new[i - 1]]
        if len(k) != len(new): tr.update(stops=[new[i] for i in k], times=[tr['times'][i] for i in k]); FIXED['double rows'] += 1
    return trips
lib.jdf_trips = jdf_trips
# two versions of one licence valid on the same dates (650614: 31.zip and 9490.zip, both 13 Dec 2026 - 11 Dec 2027): the shared rule
# takes the first; config.jdf.prefer_inner names the one to use (the version whose trips run every workday)
PREF = lib.CONFIG['jdf'].get('prefer_inner', {}); _pick = lib.pick_version
def pick_version(vs, d):
    v = _pick(vs, d)
    if v and v['lic'] in PREF:
        alt = [x for x in vs if x['inner'] == PREF[v['lic']] and x['valid_from'] == v['valid_from'] and x['valid_to'] == v['valid_to']]
        if alt: FIXED['version chosen by config'] += 1; return alt[0]
    return v
lib.pick_version = pick_version
runpy.run_path(os.path.join(HKO, '02_timetable.py'), run_name='__main__')
print('local fixes:', dict(FIXED))
import json as _j; _j.dump(DAYSPEC, open(os.path.join(ROOT, 'data', 'derived', 'day_specific.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('day-specific trips left out:', [(x['lic'], x['sp'], lib.hm(x['dep']), x['days']) for x in DAYSPEC])

# the sheet's scope: every line of scope.json, its trips on the day as counted there
import json
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8')); C = lib.load('line_class.json'); V = lib.load('versions.json')['chosen']
bad = []
for x in sc['lines']:
    # a line of two licences (two operators) is counted once in scope.json, both licences together
    if sum(V[l]['trips'] + sum(1 for y in DAYSPEC if y['lic'] == l) for l in x['lic'] if V.get(l)) != x['trips'] or not all(V.get(l) for l in x['lic']): bad.append((x['lic'], x['trips'], [V.get(l, {}).get('trips') for l in x['lic']]))
    for lic in x['lic']:
        v = V.get(lic)
        if v and not (v['valid_from'] <= sc['service_day'] <= v['valid_to']): bad.append((lic, 'not valid on the day', v['valid_from'], v['valid_to']))
print('scope check:', len(sc['lines']), 'lines,', 'all versions valid on', sc['service_day'], 'and trip counts equal' if not bad else bad)

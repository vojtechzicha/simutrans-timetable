"""JDF export -> derived/trips.json, versions.json, line_class.json: the shared odis-regional-hko/scripts/02_timetable.py, run on this
sheet with two additions (the Svitavsko reader, extended as on Pardubicko):
- a stop listed twice in a row on one trip (a terminal's arrival and departure rows, or a detour the trip does not make, which leaves
  both tariff rows of its turning stop at the same minute) is kept once; the count is printed as 'double rows';
- a trip that crosses the border (a stop named CLO or ZOLL: the coach 000273 Charkov - Pardubice, two days on the road) is put in its
  tariff order (kilometres up), its clock times made to run on past each midnight, and cut to its part in Czechia: the stops whose
  country (Zastavky) is CZ, customs points left out (CLO is not a stop: rules/bus-sheets.md "Coaches"). Its times then start on the day it
  enters or leaves Czechia.
Where two versions of a licence are valid on the same dates, config.jdf.prefer_inner names the one to read (650614).
Every other trip's running order is checked against the tariff order (the shared reader sorts a trip's stops by time alone): on this
export none is out of order.
A trip that runs only in even weeks (time code 6) is left out on a service day in an odd week, and the other way round.
Then the scope check: every licence of scope.json, its version valid on the service day, its trip count.
Run:  python3 -I -X utf8 scripts/02_timetable.py      (-I: the export is untrusted data)"""
import os, sys, runpy, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
sys.path.insert(0, HKO); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib

FIXED = collections.Counter()
# the town lines of Hranice, read for Tue 12 Jan 2027 (config.jdf.later): their versions of 2026 end on 31 December; data/raw/2027-01-12/jdf_later.zip keeps the regular files of the export of 30 Dec 2026
LATER = lib.CONFIG['jdf'].get('later', {}); LDAY = datetime.date.fromisoformat(LATER['day']) if LATER else None
def jdf_trips(tables, d):
    if LATER and tables['Linky'][0][0] in LATER['lics']: d = LDAY
    trips = lib.tramlib.jdf_trips(tables, d)             # which trips run on the day: the shared rule
    # time codes 5 (odd weeks only) and 6 (even weeks only), which the shared rule drops with the rows that have no date: 535's 12:50
    # from Hranice ends at Vysoká in odd weeks (21, 24) and at Poruba in even ones (19, 22), one bus, not two
    odd = d.isocalendar()[1] % 2 == 1; week = tables.get('_week', {})
    other = {t['sp'] for t in trips if week.get(str(t['sp'])) == {'6' if odd else '5'}}
    if other: FIXED['trips of the other week left out'] += len(other); print('  other week:', sorted(other))
    trips = [t for t in trips if t['sp'] not in other]
    zast = {r[0]: ','.join(x for x in r[1:4] if x) for r in tables['Zastavky']}
    cty = {zast[r[0]]: r[5] for r in tables['Zastavky'] if len(r) > 5}
    mins = lib.tramlib._mins; raw = collections.defaultdict(list)
    for r in tables['Zasspoje']:
        ia, idp = (10, 11) if len(r) >= 15 else (9, 10) if len(r) >= 12 else (8, 9)
        a, dp = mins(r[ia]), mins(r[idp]); t = dp if dp is not None else a
        if t is None: continue
        raw[r[1]].append((int(r[2]), zast[r[3]], a if a is not None else t, t, int(r[9 if len(r) >= 15 else 8]) if (r[9 if len(r) >= 15 else 8] or '').isdigit() else None))
    for tr in trips:
        st = [x[:4] for x in raw[str(tr['sp'])]]
        if any(x[1].endswith((',CLO', ',ZOLL')) for x in st):
            # a cross-border trip: tariff order by kilometres, times run on past midnight, cut to the Czech side of the border
            km = sorted(raw[str(tr['sp'])], key=lambda x: (x[4], x[0])); out, add, last = [], 0, -1
            for n, s_, a, t, _ in km:
                if a + add < last: add += 1440
                out.append((n, s_, a + add, t + add + (1440 if t < a else 0))); last = out[-1][3]
            # the part in Czechia: the stops whose country (Zastavky field 6) is CZ, customs points left out
            out = [x for x in out if cty.get(x[1]) == 'CZ' and not x[1].endswith((',CLO', ',ZOLL'))]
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
_tables = lib.jdf_tables
def jdf_tables(*a, **k):
    t = _tables(*a, **k); w = collections.defaultdict(set)
    for r in t['Caskody']:
        if len(r) > 4 and r[4] in ('5', '6'): w[r[1]].add(r[4])
    t['_week'] = dict(w); return t
lib.jdf_tables = jdf_tables
# two versions of one licence valid on the same dates (650614: 31.zip and 9490.zip, both 13 Dec 2026 - 11 Dec 2027): the shared rule
# takes the first; config.jdf.prefer_inner names the one to use (the version whose trips run every workday)
PREF = lib.CONFIG['jdf'].get('prefer_inner', {}); _pick = lib.pick_version
def pick_version(vs, d):
    if vs and LATER and vs[0]['lic'] in LATER['lics']: d = LDAY
    v = _pick(vs, d)
    if v and v['lic'] in PREF:
        alt = [x for x in vs if x['inner'] == PREF[v['lic']] and x['valid_from'] == v['valid_from'] and x['valid_to'] == v['valid_to']]
        if alt: FIXED['version chosen by config'] += 1; return alt[0]
    return v
lib.pick_version = pick_version
runpy.run_path(os.path.join(HKO, '02_timetable.py'), run_name='__main__')
if LATER:          # the cards keep their titles
    _c = lib.load('line_class.json')
    for _l, _n in LATER['names'].items(): _c[_l]['name'] = _n
    lib.save('line_class.json', _c)
print('local fixes:', dict(FIXED))

# the sheet's scope: every line of scope.json, its trips on the day as counted there (a line of two licences, 780403 + 920403, counts
# both together). A licence the dry run counted on an earlier day (its `day` field) must have no version on the service day.
import json
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8')); C = lib.load('line_class.json'); V = lib.load('versions.json')['chosen']
bad = []; ended = []
for x in sc['lines']:
    if x['day'] != sc['service_day']:
        for lic in x['lic']:
            if V.get(lic): bad.append((lic, 'runs on the day although the dry run counted it on', x['day']))
            else: ended.append(lic)
        continue
    n = sum(V[lic]['trips'] for lic in x['lic'] if V.get(lic))
    if n != x['trips'] or any(not V.get(lic) for lic in x['lic']): bad.append((x['lic'], x['trips'], n))
    for lic in x['lic']:
        v = V.get(lic)
        if v and not (v['valid_from'] <= (LATER['day'] if lic in LATER.get('lics', []) else sc['service_day']) <= v['valid_to']): bad.append((lic, 'not valid on the day', v['valid_from'], v['valid_to']))
print('scope check:', len(sc['lines']), 'lines,', 'all versions valid on', sc['service_day'], 'and trip counts equal' if not bad else bad,
      '; no version on the day (ended before it):', ended, '; partners of other sheets:', [(x['lic'][0], x['partner']) for x in sc['lines'] if x.get('partner')])

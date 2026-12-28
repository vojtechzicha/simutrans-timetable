"""JDF export -> derived/trips.json, versions.json, line_class.json: the shared odis-regional-hko/scripts/02_timetable.py, run on this
sheet with these additions (the Litoměřicko reader, with the odd and even weeks of Lounsko · Chomutovsko):
- the city export (JDF_mestske.zip, config.jdf.extra_zips) holds the trolleybus licences of Teplice (585101-585108, 585819), the bus export all others;
- a stop listed twice in a row on one trip (a terminal's arrival and departure rows, or a detour the trip does not make) is kept once ('double rows');
- a trip that crosses the border (001521 Litvínov - Brandov - Olbernhau, 000289 Teplice - Dubove, 000481 Teplice - Bratislava) is put in its tariff order (kilometres up),
  its clock times made to run on past each midnight, and cut to its part in Czechia; customs points left out (CLO is not a stop: rules/bus-sheets.md "Coaches");
- a trip that runs only in even weeks (time code 6) is left out on a service day in an odd week, and the other way round.
Where two versions of a licence are valid on the day, config.jdf.prefer_inner names the one to read (registers/ULK/2026-12-22/works.md): 001521 7071 (4:52, as the region
publishes it), 000481 5474 (from 18 December), 572545 6621 (the diversion until 11 April 2027), 580916 819 (from 1 January 2027).
570915 and 580924 have no version after 12 December 2026.
Every other trip's running order is checked against the tariff order.
Then the scope check: every licence of scope.json, its trip count against scope.json's (15 December 2026).
Run:  python3 -I -X utf8 scripts/02_timetable.py      (-I: the export is untrusted data)"""
import os, re, sys, runpy, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
sys.path.insert(0, HKO); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib

FIXED = collections.Counter()
CUSTOMS = lambda s: re.search(r'[,.](CLO|ZOLL)( |$)', s) is not None          # 'Brandov,CLO', 'Břeclav,CLO D2', 'Svrčinovec,št.hr.CLO': no stops
def jdf_trips(tables, d):
    trips = lib.tramlib.jdf_trips(tables, d)             # which trips run on the day: the shared rule
    # time codes 5 (odd weeks only) and 6 (even weeks only), which the shared rule drops with the rows that have no date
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
        if any(CUSTOMS(x[1]) or (cty.get(x[1]) or 'CZ') != 'CZ' for x in st):
            # a cross-border trip: tariff order by kilometres, times run on past midnight, cut to the Czech side of the border
            km = sorted(raw[str(tr['sp'])], key=lambda x: (x[4], x[0])); out, add, last = [], 0, -1
            for n, s_, a, t, _ in km:
                if a + add < last - 720: add += 1440      # a new day only when the clock drops by more than 12 hours (001101 582: two stops a minute out of tariff order)
                out.append((n, s_, a + add, t + add + (1440 if t < a else 0))); last = out[-1][3]
            # the part in Czechia: the stops whose country (Zastavky field 6) is CZ, customs points left out
            out = [x for x in out if (cty.get(x[1]) or 'CZ') == 'CZ' and not CUSTOMS(x[1])]
            out.sort(key=lambda x: (x[3], x[0]))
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
# two versions of one licence valid on the day: config.jdf.prefer_inner names the one to use
PREF = lib.CONFIG['jdf'].get('prefer_inner', {}); _pick = lib.pick_version
def pick_version(vs, d):
    v = _pick(vs, d)
    if v and v['lic'] in PREF:
        alt = [x for x in vs if x['inner'] == PREF[v['lic']] and x['valid_from'] <= d.isoformat() <= x['valid_to']]
        if alt: FIXED['version chosen by config'] += 1; return alt[0]
    return v
lib.pick_version = pick_version
runpy.run_path(os.path.join(HKO, '02_timetable.py'), run_name='__main__')
print('local fixes:', dict(FIXED))

# the sheet's scope: every line of scope.json, its trips on the day against the ones counted there (on 15 December 2026)
import json
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8')); V = lib.load('versions.json')['chosen']
DAY = lib.CONFIG['vehicle_day']; bad = []; GONE = set(lib.CONFIG['jdf']['gone'])
for x in sc['lines']:
    if set(x['lic']) <= GONE: assert not any(l in V for l in x['lic']); continue
    n = sum(V[l]['trips'] for l in x['lic'] if V.get(l))
    if n != x['trips'] or any(not V.get(l) for l in x['lic']): bad.append((x['lic'], x['trips'], n))
    for l in x['lic']:
        v = V.get(l)
        if v and not (v['valid_from'] <= DAY <= v['valid_to']): bad.append((l, 'not valid on the day', v['valid_from'], v['valid_to']))
print('scope check:', len(sc['lines']), 'licences,', len(GONE), 'without a version on the day; trip counts that differ from 15 December (licence, then, now):', bad)
print('versions read:', {l: v['inner'] for l, v in sorted(V.items())})

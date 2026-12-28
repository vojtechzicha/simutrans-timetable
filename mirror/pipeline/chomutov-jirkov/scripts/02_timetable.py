"""JDF export -> derived/trips.json, versions.json, line_class.json: the shared odis-regional-hko/scripts/02_timetable.py, run on this
sheet with the Zlín reader (zlin/scripts/02_timetable.py):
- the city export (JDF_mestske.zip, config.jdf.extra_zips) holds the trolleybus licences (traction T: 525340, 525341, 525350-525353); the bus
  export holds the bus licences 525301-525317. Both are read, one version rule over both (the latest "valid from" valid on the day, ties to the
  shortest validity). On Tuesday 12 January 2027 that is the regular version of 525303, 525314 and 525317 (their other versions, valid only
  until 31 December 2026, pass the stop Riegrova by; 525303 has a third one from 13 July 2026, older, without Jezero);
- a stop listed twice in a row on one trip is kept once ('double rows');
- a trip counts only if it runs on at least four of the five workdays of that week (here every trip runs on all five).
Every trip is put in tariff order (or its exact reverse) by its times: a ring that passes a stop twice keeps both passes.
Then the scope check: every licence of scope.json, its version valid on the service day, its trip count.
Run:  python3 -I -X utf8 scripts/02_timetable.py      (-I: the export is untrusted data)"""
import os, sys, runpy, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
sys.path.insert(0, HKO); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib

FIXED = collections.Counter(); DAYS = []
def jdf_trips(tables, d):
    trips = lib.tramlib.jdf_trips(tables, d)             # which trips run on the day: the shared rule
    if lib.CONFIG['jdf'].get('every_workday'):
        # a trip counts only if it runs on the ordinary workdays of the service day's week (Mon-Fri), at least four of five (a Mon-Thu
        # trip whose Friday twin has other minutes stays); a Tuesday-only trip or one run on fewer days is dropped and named
        wk = [d + datetime.timedelta(days=i - d.weekday()) for i in range(5)]
        runs = collections.Counter(t['sp'] for x in wk for t in lib.tramlib.jdf_trips(tables, x))
        for t in trips:
            if runs[t['sp']] < 5: DAYS.append((t['sp'], lib.tramlib.hm(t['dep']), t['fr'], runs[t['sp']]))
        trips = [t for t in trips if runs[t['sp']] >= 4]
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
# two versions of one licence with the same dates: config.jdf.prefer_inner names the one to read (none needed here)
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
print('trips not on every workday of the week (trip, departure, from, days of 5; under 4 dropped):', DAYS)

# the sheet's scope: every line of scope.json, its trips on the day as counted there
import json
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8')); C = lib.load('line_class.json'); V = lib.load('versions.json')['chosen']
DAY = lib.CONFIG['vehicle_day']; bad = []
for x in sc['lines']:
    for lic in x['lic']:
        v = V.get(lic)
        if not v: bad.append((lic, 'no version on the day')); continue
        if v['trips'] != x['trips']: bad.append((lic, 'trips', x['trips'], v['trips']))
        for d_ in (DAY, sc['service_day']):
            if not v['valid_from'] <= d_ <= v['valid_to']: bad.append((lic, 'not valid on', d_, v['valid_from'], v['valid_to']))
print('scope check:', len(sc['lines']), 'lines,', f'all versions valid on {DAY} and on the plan\'s {sc["service_day"]}, trip counts equal' if not bad else bad)
print('versions read:', {l: (v['inner'], 'city export' if v.get('zip') else 'bus export', v['valid_from'], v['valid_to'], 'DIVERSION' if v['diversion'] else 'regular') for l, v in sorted(V.items())})

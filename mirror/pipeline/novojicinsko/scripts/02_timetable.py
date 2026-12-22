"""Novojičínsko, timetable of Tue 15 Dec 2026: JDF exports of 11 Dec 2026 -> derived/trips.json, versions.json, line_class.json.
The shared odis-regional-hko/scripts/02_timetable.py with the Svitavsko reader fix (a stop listed twice in a row on one trip is kept once;
running order checked against the tariff order), and the version rule for this day: where a licence has a regular and a
diversion version both valid on 15 Dec 2026, the diversion version is taken (KODIS notice 6274: from 13 Dec 2026, for the whole timetable
year, the lines round Nový Jičín run diverted for the D48 works, via the temporary stop Šenov u N.Jičína, Jeremenkova; 621's fast trips to
15 Apr 2027, notice 5881; 927 and 929 in Hranice to 30 Apr 2027, notice 4595; 673 via Březová, škola to 28 Feb 2027; 679 to 30 Apr 2027).
config.jdf.pick {licence: inner zip} settles exports that hold two equal regular versions (they differ only in one stop's name). Run:  python3 -I -X utf8 scripts/02_timetable.py   (-I: the export is untrusted data)"""
import os, sys, runpy, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
sys.path.insert(0, HKO); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib

FIXED = collections.Counter()
def jdf_trips(tables, d):
    trips = lib.tramlib.jdf_trips(tables, d)             # which trips run on the day: the shared rule
    zast = {r[0]: ','.join(x.strip() for x in r[1:4] if x.strip()) for r in tables['Zastavky']}   # strip: "Dolní Lhota" has a blank second part
    mins = lib.tramlib._mins; raw = collections.defaultdict(list)
    for r in tables['Zasspoje']:
        ia, idp = (10, 11) if len(r) >= 15 else (9, 10) if len(r) >= 12 else (8, 9)
        a, dp = mins(r[ia]), mins(r[idp]); t = dp if dp is not None else a
        if t is None: continue
        raw[r[1]].append((int(r[2]), zast[r[3]], a if a is not None else t, t))
    for tr in trips:
        st = raw[str(tr['sp'])]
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
_pick0 = lib.pick_version
def pick_version(vs, d):
    ok = [v for v in vs if lib.day(v['valid_from']) <= d <= lib.day(v['valid_to'])]
    if not ok: return None
    want = lib.CONFIG['jdf'].get('pick', {}).get(ok[0]['lic'])
    if want: return next(v for v in ok if v['inner'] == want)
    dv = [v for v in ok if v['diversion']]
    if dv and lib.CONFIG['jdf'].get('prefer_diversion'): FIXED['diversion taken'] += 1; return _pick0(dv, d)
    return _pick0(ok, d)
lib.pick_version = pick_version
runpy.run_path(os.path.join(HKO, '02_timetable.py'), run_name='__main__')
print('local fixes:', dict(FIXED))


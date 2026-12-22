"""JDF exports of 11 Dec 2026 -> <base>/data/derived/trips.json, versions.json, line_class.json: the shared odis-regional-hko step,
run with -I (the export is untrusted data), plus one check from the Svitavsko wrapper: a stop listed twice in a row on one trip (a
terminal's arrival and departure rows, or a detour the trip does not make) is kept once, and the count is printed.
Run:  python3 -I -X utf8 scripts/02_timetable.py opavsko|opava"""
import os, sys, runpy, collections
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(os.path.dirname(HERE))
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
base = sys.argv[1]
sys.path.insert(0, HKO); os.environ['ODIS_BASE'] = os.path.join(PIPE, base); sys.argv = sys.argv[:1]
import lib
FIXED = collections.Counter()
_jt = lib.tramlib.jdf_trips
def jdf_trips(tables, d):
    trips = _jt(tables, d)
    for tr in trips:
        s = tr['stops']; k = [i for i in range(len(s)) if i == 0 or s[i] != s[i - 1]]
        if len(k) != len(s): tr.update(stops=[s[i] for i in k], times=[tr['times'][i] for i in k]); FIXED['double rows'] += 1
    return trips
lib.jdf_trips = jdf_trips
runpy.run_path(os.path.join(HKO, '02_timetable.py'), run_name='__main__')
print('local fixes:', dict(FIXED))

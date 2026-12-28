"""The Vysočina timetable reader on this sheet (registers/VYS/reader.py has every rule).    python3 -I -X utf8 scripts/02_timetable.py
A coach that does not run on the service day is read on the day scope.json names for it (790802: Thu 14 Jan 2027; as on the Kroměřížsko sheet)."""
import datetime, json, os, runpy, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); os.environ['VYS_SHEET'] = ROOT; os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); sys.argv = sys.argv[:1]; import lib
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8')); D = datetime.date.fromisoformat
OTHER = {l: D(x['day']) for x in sc['lines'] if x['kind'] == 'long' and x['day'] != sc['service_day'] for l in x['lic']}; base = lib.tramlib.jdf_trips
def jdf_trips(tables, d, *a, **k):
    l = tables['Linky'][0][0]; return base(tables, OTHER[l] if l in OTHER and d == D(sc['service_day']) else d, *a, **k)
lib.tramlib.jdf_trips = jdf_trips
runpy.run_path(os.path.join(PIPE, 'registers', 'VYS', 'reader.py'), run_name='__main__')

"""Build the sheet for a later timetable state:  python3 -I run_state.py 2026-12-15
states/<state>.json is an overlay on config.json (keys replaced one level deep). It may set
  derived        the derived folder of the state (the 29 Sep files in data/derived stay as they are)
  jdf_file       the JDF export to read, relative to this pipeline folder (in place of data/raw/<snapshot>/JDF.zip)
  timetable_day  the day whose versions and trips 02_timetable reads (vehicle_day stays the live day of the roster)
  lede_replace   [old, new] sentence of the page intro (the template says the timetable is of the vehicle day)
  output_html    the page, relative to the project root (the state's own file: the published sheet in the root stays as it is)
  entry_kind     see ../ostrava/scripts/state_steps.py
  row_order_from a schedule.json whose row order (per line, by from -> to) the state keeps: the new export lists some lines'
                 directions the other way round (its first trip of the day changed), which would reorder a built card for nothing
The scripts and lib.py are not changed: this runner patches lib's CONFIG, DERIVED and jdf_open in this process and runs
steps 02-06 as run.py does. `python3 run.py` (config.json alone) still rebuilds the 29 Sep sheet."""
import json, os, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib
st = sys.argv[1]; S = json.load(open(os.path.join(lib.ROOT, 'states', st + '.json'), encoding='utf-8'))
for k, v in S.items():
    if k.startswith('_') or k in ('derived', 'jdf_file', 'timetable_day', 'lede_replace', 'entry_kind'): continue
    if isinstance(v, dict) and isinstance(lib.CONFIG.get(k), dict): lib.CONFIG[k].update(v)
    else: lib.CONFIG[k] = v
lib.DERIVED = os.path.join(lib.ROOT, S['derived']); os.makedirs(lib.DERIVED, exist_ok=True)
JDF = os.path.normpath(os.path.join(lib.ROOT, S['jdf_file']))
_open = lib.jdf_open
lib.jdf_open = lambda p: _open(JDF if p.endswith('JDF.zip') else p)
os.chdir(HERE)
for s in ['02_timetable.py', '03_fleet.py', '04_roster.py', '05_schedule.py', '06_render.py']:
    print('==', s, flush=True)
    vd = lib.CONFIG['vehicle_day']
    if s == '02_timetable.py' and S.get('timetable_day'): lib.CONFIG['vehicle_day'] = S['timetable_day']
    runpy.run_path(os.path.join(HERE, s), run_name='__main__')
    lib.CONFIG['vehicle_day'] = vd
    if s == '05_schedule.py' and S.get('row_order_from'):
        old = json.load(open(os.path.join(lib.ROOT, S['row_order_from']), encoding='utf-8')); new = lib.load('schedule.json')
        for L, rows in new.items():
            o = [(r['fr'], r['to']) for r in old.get(L, [])]
            rows.sort(key=lambda r: o.index((r['fr'], r['to'])) if (r['fr'], r['to']) in o else len(o))
        lib.save('schedule.json', new)
if S.get('lede_replace'):
    out = os.path.join(lib.PROJECT, lib.CONFIG['output_html']); h = open(out, encoding='utf-8').read()
    a, b = S['lede_replace']; assert h.count(a) == 1, 'lede sentence not found once'
    open(out, 'w', encoding='utf-8').write(h.replace(a, b))
if S.get('entry_kind'):
    import importlib.util
    sp = importlib.util.spec_from_file_location('state_steps', os.path.join(os.path.dirname(lib.ROOT), 'ostrava', 'scripts', 'state_steps.py'))
    steps = importlib.util.module_from_spec(sp); sp.loader.exec_module(steps); steps.entry_kind(lib, S['entry_kind'])

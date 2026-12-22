"""Build the sheet for a later timetable state:  python3 -I run_state.py 2026-12-15
states/<state>.json is an overlay on config.json (keys replaced one level deep). It may set
  derived   the derived folder of the state (the 20 Oct files in data/derived stay as they are)
  jdf_file  the JDF export to read, relative to this pipeline folder (in place of data/raw/<timetable.snapshot>/JDF.zip)
  output_html  the page, relative to the project root (the state's own file: the published sheet in the root stays as it is)
  resize, game_roster, entry_kind  see state_steps.py
The scripts and lib.py are not changed: this runner patches lib's CONFIG, DERIVED and jdf_open in this process and runs
steps 02, 03, 05, 04, 04b and 06 as run.py does. `python3 run.py` (config.json alone) still rebuilds the 20 Oct sheet."""
import json, os, runpy, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib
st = sys.argv[1]; S = json.load(open(os.path.join(lib.ROOT, 'states', st + '.json'), encoding='utf-8'))
for k, v in S.items():
    if k.startswith('_') or k in ('derived', 'jdf_file', 'resize', 'game_roster', 'entry_kind'): continue
    if isinstance(v, dict) and isinstance(lib.CONFIG.get(k), dict): lib.CONFIG[k].update(v)
    else: lib.CONFIG[k] = v
lib.DERIVED = os.path.join(lib.ROOT, S['derived']); os.makedirs(lib.DERIVED, exist_ok=True)
JDF = os.path.normpath(os.path.join(lib.ROOT, S['jdf_file']))
_open = lib.jdf_open
lib.jdf_open = lambda p: _open(JDF if p.endswith('JDF.zip') else p)
os.chdir(HERE)
import state_steps as steps
for s in ['02_timetable.py', '03_fleet.py', '05_schedule.py', '04_roster.py', '04b_rebase.py', '06_render.py']:
    print('==', s, flush=True); runpy.run_path(os.path.join(HERE, s), run_name='__main__')
    if s == '04b_rebase.py' and S.get('resize'): steps.resize(lib, S['resize'])
    if s == '04b_rebase.py' and S.get('game_roster'): steps.game_roster(lib, S['game_roster'])
if S.get('entry_kind'): steps.entry_kind(lib, S['entry_kind'])

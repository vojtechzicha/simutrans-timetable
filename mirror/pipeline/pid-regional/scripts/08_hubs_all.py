"""The hub chain after any design change (4 Dec 2026): run_oblast --final (all) -> 08b_hub_timed (every line of a hub's guaranteed
connections timed) -> run_oblast --final (all) -> 06_render -> 08d_prune_timed (timed stops no row shows) -> 08c_real_stands
(PID stands as bays) -> 00_config + 06_render. 04_vehicles is not run here (buses change only on purpose).
usage: python 08_hubs_all.py"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); HOME = os.path.dirname(HERE)
OB = [o['id'] for o in json.load(open(os.path.join(HOME, 'config.json'), encoding='utf-8'))['oblasti']]
def run(*a, quiet=True):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + list(a), cwd=HERE, capture_output=True, text=True, encoding='utf-8')
    if r.returncode: sys.exit(f'FAILED {a}: {r.stdout[-1500:]}{r.stderr[-1500:]}')
    if not quiet: print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else '')
for o in OB: run('run_oblast.py', o, '--final')
run('08b_hub_timed.py', quiet=False)
for o in OB: run('run_oblast.py', o, '--final')
for o in OB: run('06_render.py', o)
run('08d_prune_timed.py', quiet=False)
run('08c_real_stands.py', quiet=False)
for o in OB: run('00_config.py', o, '--final'); run('06_render.py', o)
print('done')

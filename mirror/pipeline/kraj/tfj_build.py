"""Frýdek-Místek, Třinec and Frýdecko · Těšínsko in one go, from pipeline/:
python3 -X utf8 kraj/tfj_build.py            pages from the present schedule and the newest registers/MSK/<date>/roster.json, then the checks
python3 -X utf8 kraj/tfj_build.py --lines    after a change of odis-regional-tfj/authoring/{lines,notes}_2026_12_22.py: the state first (config, schedule, stop lists);
                                             then run registers/MSK/roster.py <date> and this script again without --lines"""
import os, subprocess, sys
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = 'odis-regional-tfj/states/2026-12-15'; HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
PAGES = ('frydek-mistek', 'trinec', 'frydecko-tesinsko')
def run(*a, cwd=PIPE):
    print('==', *a, flush=True); r = subprocess.run([sys.executable, '-X', 'utf8', *a], cwd=cwd)
    if r.returncode: sys.exit(r.returncode)
if '--lines' in sys.argv:
    run('odis-regional-tfj/authoring/new_state_2026_12_15.py'); run('05_schedule.py', '--base', BASE, cwd=HKO); run('kraj/tfj_stops.py')
    print('now: python3 -I registers/MSK/roster.py <date>, then python3 -X utf8 kraj/tfj_build.py'); sys.exit()
run('odis-regional-tfj/authoring/msk_buses.py'); run('06_render.py', '--base', BASE, cwd=HKO)      # the state's own page
run('kraj/tfj_stops.py'); run('kraj/tfj_pages.py')
for p in PAGES: run('kraj/build.py', p)
for p in PAGES: run('check.py', p, cwd=os.path.join(PIPE, 'kraj'))
run('kraj/tfj_check.py')

"""Bruntálsko on the 15 Dec 2026 timetable:  python3 -X utf8 scripts/run.py [--audits]
set_config, the shared odis-regional-hko 02_timetable (with --base bruntalsko), 02b_other_days (152), 02c_joined (the runs one bus drives straight on), 02d_other_buses (every other licence at the stops of Left out), set_lines (the design),
the shared 03_read and 05_schedule, 05b_joined (joined rows, buses needed), check_trips (every real trip against every typed departure), make_spec.
The buses come from registers/MSK/<date>/roster.json (vehicles.py). A new handout with the same lines needs only: make_spec.py, kraj/build.py bruntalsko, check_page.py.
The cards are drawn by kraj/adapters/bruntalsko.py at build time (python3 kraj/build.py bruntalsko, then scripts/check_page.py); the shared 01_live / 04_roster / 06_render are not run.
--audits writes the shared audits into audit-*.txt / audit-step4.md."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts'); B = ['--base', 'bruntalsko']; PY = [sys.executable, '-X', 'utf8']; PI = [sys.executable, '-I', '-X', 'utf8']
def run(cmd, **k):
    r = subprocess.run(cmd, **k)
    if r.returncode: sys.exit(r.returncode)
for name, cmd, cwd in (('set_config', PY + [os.path.join(ROOT, 'authoring', 'set_config.py')], HERE), ('02_timetable', PY + [os.path.join(HKO, '02_timetable.py')] + B, HKO),
                       ('02b_other_days', PI + [os.path.join(HERE, '02b_other_days.py')], HERE), ('02c_joined', PI + [os.path.join(HERE, '02c_joined.py')], HERE),
                       ('02d_other_buses', PI + [os.path.join(HERE, '02d_other_buses.py')], HERE), ('set_lines', PY + [os.path.join(ROOT, 'authoring', 'set_lines.py')], HERE), ('03_read', PY + [os.path.join(HKO, '03_read.py')] + B, HKO),
                       ('05_schedule', PY + [os.path.join(HKO, '05_schedule.py')] + B, HKO), ('05b_joined', PY + [os.path.join(HERE, '05b_joined.py')], HERE),
                       ('check_trips', PI + [os.path.join(HERE, 'check_trips.py'), '--quiet', '--json', os.path.join(ROOT, 'data', 'derived', 'check_trips.json')], HERE),
                       ('make_spec', PY + [os.path.join(HERE, 'make_spec.py')], HERE)):
    print('==', name, flush=True); run(cmd, cwd=cwd)
if '--audits' in sys.argv:
    A = os.path.join(PIPE, 'audit'); env = dict(os.environ, AUDIT_SHEETS='bruntalsko')
    run(PY + [os.path.join(A, 'step4_regional.py'), 'bruntalsko', '--md', os.path.join(ROOT, 'audit-step4.md')], cwd=HERE)
    for s in ('branch', 'path', 'passing'):
        with open(os.path.join(ROOT, f'audit-{s}.txt'), 'w', encoding='utf-8') as f: run(PY + [os.path.join(A, f'{s}_check.py')], cwd=HERE, env=env, stdout=f)
        print('audit', s, sum(1 for l in open(os.path.join(ROOT, f'audit-{s}.txt'), encoding='utf-8')), 'lines')
    with open(os.path.join(ROOT, 'audit-trips.txt'), 'w', encoding='utf-8') as f: run(PI + [os.path.join(HERE, 'check_trips.py')], cwd=HERE, stdout=f)

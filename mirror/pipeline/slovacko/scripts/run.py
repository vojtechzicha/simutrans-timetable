"""Uherskohradišťsko: timetable, reading and schedule.  python3 -X utf8 scripts/run.py [--audits]
02_timetable (local wrapper of the shared step, run with -I), then the shared odis-regional-hko steps with --base slovacko:
03_read, 05_schedule; 06_checks writes the To check entries into config.json, 07_links the run-on ledger; 05b_busy lists how busy each Simutrans line is. 04_roster and 06_render are not run here (buses and the page come later). --audits also runs the four
audits into audit-*.txt / audit-step4.md."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
def run(cmd, **k):
    r = subprocess.run(cmd, **k)
    if r.returncode: sys.exit(r.returncode)
for name, cmd in (('00_config', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_config.py')]),
                  ('02_timetable', [sys.executable, '-I', '-X', 'utf8', os.path.join(HERE, '02_timetable.py')]),
                  ('set_lines', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_lines.py')]),
                  ('03_read', [sys.executable, '-X', 'utf8', os.path.join(HKO, '03_read.py'), '--base', 'slovacko']),
                  ('05_schedule', [sys.executable, '-X', 'utf8', os.path.join(HKO, '05_schedule.py'), '--base', 'slovacko']),
                  ('06_checks', [sys.executable, '-X', 'utf8', os.path.join(HERE, '06_checks.py')]),
                  ('07_links', [sys.executable, '-X', 'utf8', os.path.join(HERE, '07_links.py')]),
                  ('05b_busy', [sys.executable, '-X', 'utf8', os.path.join(HERE, '05b_busy.py')])):
    if name == 'set_lines' and not os.path.exists(cmd[-1]): continue
    print('==', name, flush=True); run(cmd, cwd=HERE)
if '--audits' in sys.argv:
    A = os.path.join(PIPE, 'audit'); env = dict(os.environ, AUDIT_SHEETS='slovacko')
    run([sys.executable, '-X', 'utf8', os.path.join(A, 'step4_regional.py'), 'slovacko', '--md', os.path.join(ROOT, 'audit-step4.md')], cwd=HERE)
    for s in ('branch', 'path', 'passing'):
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(A, f'{s}_check.py')], cwd=HERE, env=env, stdout=subprocess.PIPE)
        if r.returncode: sys.exit(r.returncode)
        open(os.path.join(ROOT, f'audit-{s}.txt'), 'wb').write(r.stdout)      # the text first, then the file: a pipe into OneDrive can time out
        print('audit', s, sum(1 for l in open(os.path.join(ROOT, f'audit-{s}.txt'), encoding='utf-8')), 'lines')

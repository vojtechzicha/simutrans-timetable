"""Olomoucko: timetable, reading and schedule.  python3 -X utf8 scripts/run.py [--audits]
02_timetable (local wrapper of the shared step, run with -I), then the shared odis-regional-hko steps with --base olomoucko:
03_read, 05_schedule; 05c_coverage takes the stops of left-out coaches off the coverage list; 05b_busy lists how busy each Simutrans line is. 04_roster and 06_render are not run here (buses and the page come later). --audits also runs the four
audits into audit-*.txt / audit-step4.md, simplify_check against the draft, the page's own checks (06_check.py -> audit-trips.txt, 07_settle.py -> audit-settle.txt) and writes method-check-2026-12-22.md."""
import os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
def run(cmd, **k):
    r = subprocess.run(cmd, **k)
    if r.returncode: sys.exit(r.returncode)
for name, cmd in (('00_config', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_config.py')]),
                  ('02_timetable', [sys.executable, '-I', '-X', 'utf8', os.path.join(HERE, '02_timetable.py')]),
                  ('set_lines', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_lines.py')]),
                  ('03_read', [sys.executable, '-X', 'utf8', os.path.join(HKO, '03_read.py'), '--base', 'olomoucko']),
                  ('05_schedule', [sys.executable, '-X', 'utf8', os.path.join(HKO, '05_schedule.py'), '--base', 'olomoucko']),
                  ('05c_coverage', [sys.executable, '-X', 'utf8', os.path.join(HERE, '05c_coverage.py')]),
                  ('05b_busy', [sys.executable, '-X', 'utf8', os.path.join(HERE, '05b_busy.py')])):
    if name == 'set_lines' and not os.path.exists(cmd[-1]): continue
    print('==', name, flush=True); run(cmd, cwd=HERE)
if '--audits' in sys.argv:
    # each audit's output is read first and written here, with a second look at the size: a file in OneDrive can come out empty (22 Dec 2026)
    A = os.path.join(PIPE, 'audit'); env = dict(os.environ, AUDIT_SHEETS='olomoucko')
    def keep(cmd, name, **k):
        r = subprocess.run(cmd, stdout=subprocess.PIPE, **k)
        if r.returncode: sys.exit(r.returncode)
        for _ in range(5):
            try:
                with open(os.path.join(ROOT, name), 'wb') as f: f.write(r.stdout)
                if os.path.getsize(os.path.join(ROOT, name)) == len(r.stdout): break
            except OSError as e: print('again', name, e); time.sleep(2)
        else: sys.exit(f'{name} could not be written')
        print('audit', name, len(r.stdout.decode().splitlines()), 'lines')
    run([sys.executable, '-X', 'utf8', os.path.join(A, 'step4_regional.py'), 'olomoucko', '--md', os.path.join(ROOT, 'audit-step4.md')], cwd=HERE)
    for s in ('branch', 'path', 'passing'): keep([sys.executable, '-X', 'utf8', os.path.join(A, f'{s}_check.py')], f'audit-{s}.txt', cwd=HERE, env=env)
    keep([sys.executable, '-X', 'utf8', os.path.join(A, 'simplify_check.py'), 'olomoucko', '--before', os.path.join(PIPE, '_snapshots', 'olk-2026-12-22', 'olomoucko', 'data', 'derived')], 'audit-simplify.txt', cwd=HERE)
    keep([sys.executable, '-X', 'utf8', os.path.join(HERE, '06_check.py'), '--trips'], 'audit-trips.txt', cwd=HERE)
    keep([sys.executable, '-X', 'utf8', os.path.join(HERE, '07_settle.py')], 'audit-settle.txt', cwd=HERE)
    run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'write_method_check.py')], cwd=HERE)

"""Velkomeziříčsko · Bystřicko: timetable, reading and schedule.  python3 -X utf8 scripts/run.py [--audits]
02_timetable (local wrapper of the shared step, run with -I), then the shared odis-regional-hko steps with --base velkomeziricsko:
03_read, 05_schedule; 05c_timing types the timing points on the way (real − 60); 05d_ops names both operators of a line with two licences; 05b_busy lists how busy each Simutrans line is. 04_roster and 06_render are not run here (buses and the page come later). --audits also runs the four
audits into audit-*.txt / audit-step4.md."""
import os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
def run(cmd, **k):
    r = subprocess.run(cmd, **k)
    if r.returncode: sys.exit(r.returncode)
for name, cmd in (('00_config', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_config.py')]),
                  ('02_timetable', [sys.executable, '-I', '-X', 'utf8', os.path.join(HERE, '02_timetable.py')]),
                  ('set_lines', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_lines.py')]),
                  ('03_read', [sys.executable, '-X', 'utf8', os.path.join(HKO, '03_read.py'), '--base', 'velkomeziricsko']),
                  ('05_schedule', [sys.executable, '-X', 'utf8', os.path.join(HKO, '05_schedule.py'), '--base', 'velkomeziricsko']),
                  ('05c_timing', [sys.executable, '-X', 'utf8', os.path.join(HERE, '05c_timing.py')]),
                  ('05d_ops', [sys.executable, '-X', 'utf8', os.path.join(HERE, '05d_ops.py')]),
                  ('05b_busy', [sys.executable, '-X', 'utf8', os.path.join(HERE, '05b_busy.py')])):
    if name == 'set_lines' and not os.path.exists(cmd[-1]): continue
    print('==', name, flush=True); run(cmd, cwd=HERE)
if '--audits' in sys.argv:
    A = os.path.join(PIPE, 'audit'); env = dict(os.environ, AUDIT_SHEETS='velkomeziricsko')
    run([sys.executable, '-X', 'utf8', os.path.join(A, 'step4_regional.py'), 'velkomeziricsko', '--md', os.path.join(ROOT, 'audit-step4.md')], cwd=HERE)
    for s in ('branch', 'path', 'passing'):          # the output is caught here and written once: a slow OneDrive file made the audit itself fail while it printed (23 Dec 2026)
        t = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(A, f'{s}_check.py')], cwd=HERE, env=env, stdout=subprocess.PIPE)
        if t.returncode: sys.exit(t.returncode)
        f = os.path.join(ROOT, f'audit-{s}.txt')
        for k in range(5):
            try:
                with open(f, 'wb') as h: h.write(t.stdout)
                break
            except OSError:
                if k == 4: raise
                time.sleep(3)
        print('audit', s, t.stdout.count(b'\n'), 'lines')
